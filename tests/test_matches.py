from __future__ import annotations

from datetime import datetime

import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from matches.models import (
    Match,
    MatchParticipant,
    MatchResult,
    MatchStatus,
    MatchStatusHistory,
    ParticipantRole,
)
from matches.services import create_match, record_match_status, set_match_result

from tests import factories


@pytest.mark.django_db
def test_create_match_creates_participants_and_status_history() -> None:
    match = factories.match()

    assert match.participants.count() == 2
    assert match.status_history.count() == 1
    assert set(match.participants.values_list("role", flat=True)) == {
        ParticipantRole.HOME,
        ParticipantRole.AWAY,
    }


@pytest.mark.django_db
def test_match_rejects_same_home_and_away_team_before_write() -> None:
    country = factories.country()
    competition = factories.competition(country_obj=country)
    season = factories.season(competition_obj=competition)
    team = factories.team(country_obj=country)

    with pytest.raises(ValidationError):
        create_match(
            competition=competition,
            season=season,
            home_team=team,
            away_team=team,
            kickoff_at=factories.aware_datetime(),
        )


@pytest.mark.django_db
def test_match_rejects_same_home_and_away_team_at_database_level() -> None:
    country = factories.country()
    competition = factories.competition(country_obj=country)
    season = factories.season(competition_obj=competition)
    team = factories.team(country_obj=country)

    with pytest.raises(IntegrityError):
        Match.objects.create(
            competition=competition,
            season=season,
            home_team=team,
            away_team=team,
            scheduled_kickoff_at=factories.aware_datetime(),
            current_kickoff_at=factories.aware_datetime(),
            status=MatchStatus.SCHEDULED,
            status_observed_at=factories.aware_datetime(),
        )


@pytest.mark.django_db
def test_match_rejects_naive_kickoff() -> None:
    country = factories.country()
    competition = factories.competition(country_obj=country)
    season = factories.season(competition_obj=competition)

    with pytest.raises(ValidationError):
        create_match(
            competition=competition,
            season=season,
            home_team=factories.team(country_obj=country, name="Arsenal"),
            away_team=factories.team(country_obj=country, name="Chelsea"),
            kickoff_at=datetime(2026, 8, 18, 12, 0),
        )


@pytest.mark.django_db
def test_match_participant_role_is_unique_per_match() -> None:
    match = factories.match()

    with pytest.raises(IntegrityError):
        MatchParticipant.objects.create(
            match=match,
            team=match.away_team,
            role=ParticipantRole.HOME,
        )


@pytest.mark.django_db
def test_match_participant_rejects_unknown_third_role_at_database_level() -> None:
    match = factories.match()
    third_team = factories.team(name="Tottenham")

    with pytest.raises(IntegrityError):
        MatchParticipant.objects.create(
            match=match,
            team=third_team,
            role="NEUTRAL",
        )


@pytest.mark.django_db
def test_match_participant_rejects_team_that_does_not_match_role_before_write() -> None:
    match = factories.match()
    third_team = factories.team(name="Tottenham")
    participant = MatchParticipant(match=match, team=third_team, role=ParticipantRole.HOME)

    with pytest.raises(ValidationError):
        participant.full_clean()


@pytest.mark.django_db
def test_match_has_single_result() -> None:
    match = factories.match()
    set_match_result(
        match=match,
        home_goals=2,
        away_goals=1,
        confirmed_at=factories.aware_datetime(hour=17),
    )

    with pytest.raises(ValidationError):
        set_match_result(
            match=match,
            home_goals=3,
            away_goals=1,
            confirmed_at=factories.aware_datetime(hour=18),
        )


@pytest.mark.django_db
def test_match_result_rejects_negative_goals_at_database_level() -> None:
    match = factories.match()

    with pytest.raises(IntegrityError):
        MatchResult.objects.create(
            match=match,
            home_goals=-1,
            away_goals=0,
            confirmed_at=factories.aware_datetime(hour=17),
        )


@pytest.mark.django_db
def test_status_changes_are_recorded_without_overwriting_history() -> None:
    match = factories.match()
    old_version = match.kickoff_version

    history = record_match_status(
        match=match,
        status=MatchStatus.POSTPONED,
        observed_at=factories.aware_datetime(hour=13),
        kickoff_at=factories.aware_datetime(day=19),
    )
    match.refresh_from_db()

    assert history.status == MatchStatus.POSTPONED
    assert match.status == MatchStatus.POSTPONED
    assert match.kickoff_version == old_version + 1
    assert MatchStatusHistory.objects.filter(match=match).count() == 2
