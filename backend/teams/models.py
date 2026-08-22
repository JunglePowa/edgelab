from __future__ import annotations

import uuid

from competitions.models import Country, TimestampedModel
from django.db import models


class Team(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    country = models.ForeignKey(
        Country,
        on_delete=models.PROTECT,
        related_name="teams",
        null=True,
        blank=True,
    )
    canonical_name = models.CharField(max_length=160)
    short_name = models.CharField(max_length=80, blank=True)
    founded_year = models.PositiveSmallIntegerField(null=True, blank=True)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["canonical_name"]
        indexes = [
            models.Index(fields=["canonical_name"], name="team_canonical_name_idx"),
            models.Index(fields=["country", "canonical_name"], name="team_country_name_idx"),
        ]

    def __str__(self) -> str:
        return self.canonical_name


class TeamAlias(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="aliases")
    normalized_alias = models.CharField(max_length=180)
    display_alias = models.CharField(max_length=180)
    provider = models.ForeignKey(
        "providers.DataProvider",
        on_delete=models.PROTECT,
        related_name="team_aliases",
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["normalized_alias"]
        constraints = [
            models.UniqueConstraint(
                fields=["team", "provider", "normalized_alias"],
                name="team_alias_unique_team_provider",
            ),
            models.UniqueConstraint(
                fields=["team", "normalized_alias"],
                condition=models.Q(provider__isnull=True),
                name="team_alias_unique_team_global",
            ),
        ]
        indexes = [
            models.Index(fields=["team", "normalized_alias"], name="team_alias_team_alias_idx"),
        ]

    def __str__(self) -> str:
        return self.display_alias
