from __future__ import annotations

import uuid

from competitions.models import Competition, Season, TimestampedModel
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.utils import timezone
from teams.models import Team


class MatchStatus(models.TextChoices):
    SCHEDULED = "SCHEDULED", "Scheduled"
    POSTPONED = "POSTPONED", "Postponed"
    CANCELLED = "CANCELLED", "Cancelled"
    IN_PROGRESS = "IN_PROGRESS", "In progress"
    SUSPENDED = "SUSPENDED", "Suspended"
    FINISHED = "FINISHED", "Finished"
    ABANDONED = "ABANDONED", "Abandoned"
    UNKNOWN = "UNKNOWN", "Unknown"


class ParticipantRole(models.TextChoices):
    HOME = "HOME", "Home"
    AWAY = "AWAY", "Away"


class SettlementStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    WON = "WON", "Won"
    LOST = "LOST", "Lost"
    VOID = "VOID", "Void"
    HALF_WON = "HALF_WON", "Half won"
    HALF_LOST = "HALF_LOST", "Half lost"
    CANCELLED = "CANCELLED", "Cancelled"


class Match(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    competition = models.ForeignKey(
        Competition,
        on_delete=models.PROTECT,
        related_name="matches",
    )
    season = models.ForeignKey(Season, on_delete=models.PROTECT, related_name="matches")
    home_team = models.ForeignKey(
        Team,
        on_delete=models.PROTECT,
        related_name="home_matches",
    )
    away_team = models.ForeignKey(
        Team,
        on_delete=models.PROTECT,
        related_name="away_matches",
    )
    scheduled_kickoff_at = models.DateTimeField()
    current_kickoff_at = models.DateTimeField()
    kickoff_version = models.PositiveIntegerField(default=1)
    status = models.CharField(
        max_length=24,
        choices=MatchStatus.choices,
        default=MatchStatus.SCHEDULED,
    )
    status_observed_at = models.DateTimeField()
    round_label = models.CharField(max_length=64, blank=True)
    neutral_venue = models.BooleanField(default=False)

    class Meta:
        ordering = ["current_kickoff_at"]
        constraints = [
            models.CheckConstraint(
                condition=~Q(home_team=models.F("away_team")),
                name="match_home_team_not_away_team",
            ),
            models.CheckConstraint(
                condition=Q(status__in=MatchStatus.values),
                name="match_status_valid",
            ),
        ]
        indexes = [
            models.Index(fields=["season", "current_kickoff_at"], name="match_season_kickoff_idx"),
            models.Index(
                fields=["home_team", "-current_kickoff_at"],
                name="match_home_kickoff_desc_idx",
            ),
            models.Index(
                fields=["away_team", "-current_kickoff_at"],
                name="match_away_kickoff_desc_idx",
            ),
            models.Index(fields=["status", "current_kickoff_at"], name="match_status_kickoff_idx"),
        ]

    def clean(self) -> None:
        super().clean()
        if self.home_team_id and self.home_team_id == self.away_team_id:
            raise ValidationError("home_team and away_team must be different.")
        if (
            self.season_id
            and self.competition_id
            and self.season.competition_id != self.competition_id
        ):
            raise ValidationError("Match season must belong to match competition.")
        if self.scheduled_kickoff_at and timezone.is_naive(self.scheduled_kickoff_at):
            raise ValidationError("scheduled_kickoff_at must be timezone-aware.")
        if self.current_kickoff_at and timezone.is_naive(self.current_kickoff_at):
            raise ValidationError("current_kickoff_at must be timezone-aware.")
        if self.status_observed_at and timezone.is_naive(self.status_observed_at):
            raise ValidationError("status_observed_at must be timezone-aware.")

    def __str__(self) -> str:
        return f"{self.home_team} vs {self.away_team} ({self.current_kickoff_at:%Y-%m-%d})"


class MatchParticipant(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="participants")
    team = models.ForeignKey(Team, on_delete=models.PROTECT, related_name="match_participations")
    role = models.CharField(max_length=8, choices=ParticipantRole.choices)

    class Meta:
        ordering = ["match", "role"]
        constraints = [
            models.UniqueConstraint(fields=["match", "role"], name="match_participant_unique_role"),
            models.UniqueConstraint(fields=["match", "team"], name="match_participant_unique_team"),
            models.CheckConstraint(
                condition=Q(role__in=ParticipantRole.values),
                name="match_participant_role_valid",
            ),
        ]
        indexes = [
            models.Index(fields=["team", "match"], name="match_participant_team_idx"),
        ]

    def clean(self) -> None:
        super().clean()
        if not self.match_id or not self.team_id:
            return
        if self.role == ParticipantRole.HOME and self.team_id != self.match.home_team_id:
            raise ValidationError("HOME participant must match match.home_team.")
        if self.role == ParticipantRole.AWAY and self.team_id != self.match.away_team_id:
            raise ValidationError("AWAY participant must match match.away_team.")

    def __str__(self) -> str:
        return f"{self.match_id}:{self.role}:{self.team_id}"


class MatchResult(TimestampedModel):
    match = models.OneToOneField(
        Match,
        on_delete=models.PROTECT,
        primary_key=True,
        related_name="result",
    )
    home_goals = models.PositiveSmallIntegerField()
    away_goals = models.PositiveSmallIntegerField()
    settlement_status = models.CharField(
        max_length=20,
        choices=SettlementStatus.choices,
        default=SettlementStatus.PENDING,
    )
    confirmed_at = models.DateTimeField()

    class Meta:
        ordering = ["-confirmed_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(settlement_status__in=SettlementStatus.values),
                name="match_result_settlement_status_valid",
            ),
            models.CheckConstraint(
                condition=Q(home_goals__gte=0),
                name="match_result_home_goals_nonnegative",
            ),
            models.CheckConstraint(
                condition=Q(away_goals__gte=0),
                name="match_result_away_goals_nonnegative",
            ),
        ]

    def clean(self) -> None:
        super().clean()
        if self.confirmed_at and timezone.is_naive(self.confirmed_at):
            raise ValidationError("confirmed_at must be timezone-aware.")

    def __str__(self) -> str:
        return f"{self.home_goals}-{self.away_goals}"


class MatchStatusHistory(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="status_history")
    kickoff_at = models.DateTimeField()
    status = models.CharField(max_length=24, choices=MatchStatus.choices)
    observed_at = models.DateTimeField()
    provider = models.ForeignKey(
        "providers.DataProvider",
        on_delete=models.PROTECT,
        related_name="match_status_history",
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["match", "observed_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["match", "observed_at", "provider"],
                name="match_status_history_unique_observation",
            ),
            models.CheckConstraint(
                condition=Q(status__in=MatchStatus.values),
                name="match_status_history_status_valid",
            ),
        ]
        indexes = [
            models.Index(fields=["match", "observed_at"], name="match_hist_match_obs_idx"),
            models.Index(fields=["provider", "observed_at"], name="match_hist_provider_idx"),
        ]

    def clean(self) -> None:
        super().clean()
        if self.kickoff_at and timezone.is_naive(self.kickoff_at):
            raise ValidationError("kickoff_at must be timezone-aware.")
        if self.observed_at and timezone.is_naive(self.observed_at):
            raise ValidationError("observed_at must be timezone-aware.")

    def __str__(self) -> str:
        return f"{self.match_id}:{self.status}@{self.observed_at.isoformat()}"
