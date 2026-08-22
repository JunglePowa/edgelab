from __future__ import annotations

from datetime import datetime

from competitions.models import Competition, Season
from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone
from providers.models import DataProvider
from teams.models import Team

from matches.models import (
    Match,
    MatchParticipant,
    MatchResult,
    MatchStatus,
    MatchStatusHistory,
    ParticipantRole,
    SettlementStatus,
)


def _require_aware(value: datetime, field_name: str) -> None:
    if timezone.is_naive(value):
        raise ValidationError(f"{field_name} must be timezone-aware.")


@transaction.atomic
def create_match(
    *,
    competition: Competition,
    season: Season,
    home_team: Team,
    away_team: Team,
    kickoff_at: datetime,
    status_observed_at: datetime | None = None,
    round_label: str = "",
    neutral_venue: bool = False,
) -> Match:
    _require_aware(kickoff_at, "kickoff_at")
    observed_at = status_observed_at or timezone.now()
    _require_aware(observed_at, "status_observed_at")
    if home_team.id == away_team.id:
        raise ValidationError("home_team and away_team must be different.")
    if season.competition_id != competition.id:
        raise ValidationError("Match season must belong to match competition.")

    match = Match(
        competition=competition,
        season=season,
        home_team=home_team,
        away_team=away_team,
        scheduled_kickoff_at=kickoff_at,
        current_kickoff_at=kickoff_at,
        status=MatchStatus.SCHEDULED,
        status_observed_at=observed_at,
        round_label=round_label,
        neutral_venue=neutral_venue,
    )
    match.full_clean()
    match.save()
    MatchParticipant.objects.bulk_create(
        [
            MatchParticipant(match=match, team=home_team, role=ParticipantRole.HOME),
            MatchParticipant(match=match, team=away_team, role=ParticipantRole.AWAY),
        ]
    )
    MatchStatusHistory.objects.create(
        match=match,
        kickoff_at=kickoff_at,
        status=MatchStatus.SCHEDULED,
        observed_at=observed_at,
    )
    return match


@transaction.atomic
def record_match_status(
    *,
    match: Match,
    status: str | MatchStatus,
    observed_at: datetime,
    kickoff_at: datetime | None = None,
    provider: DataProvider | None = None,
) -> MatchStatusHistory:
    target_kickoff = kickoff_at or match.current_kickoff_at
    _require_aware(target_kickoff, "kickoff_at")
    _require_aware(observed_at, "observed_at")
    if target_kickoff != match.current_kickoff_at:
        match.kickoff_version += 1
        match.current_kickoff_at = target_kickoff
    match.status = str(status)
    match.status_observed_at = observed_at
    match.full_clean()
    match.save(
        update_fields=[
            "current_kickoff_at",
            "kickoff_version",
            "status",
            "status_observed_at",
            "updated_at",
        ]
    )
    history = MatchStatusHistory(
        match=match,
        kickoff_at=target_kickoff,
        status=str(status),
        observed_at=observed_at,
        provider=provider,
    )
    history.full_clean()
    history.save()
    return history


@transaction.atomic
def set_match_result(
    *,
    match: Match,
    home_goals: int,
    away_goals: int,
    confirmed_at: datetime,
    settlement_status: str | SettlementStatus = SettlementStatus.PENDING,
) -> MatchResult:
    _require_aware(confirmed_at, "confirmed_at")
    if hasattr(match, "result"):
        raise ValidationError("Match already has a final result.")
    result = MatchResult(
        match=match,
        home_goals=home_goals,
        away_goals=away_goals,
        settlement_status=str(settlement_status),
        confirmed_at=confirmed_at,
    )
    result.full_clean()
    result.save()
    record_match_status(match=match, status=MatchStatus.FINISHED, observed_at=confirmed_at)
    return result
