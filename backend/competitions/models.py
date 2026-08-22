from __future__ import annotations

import uuid

from django.db import models
from django.db.models import Q


class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Country(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=3, unique=True)
    name = models.CharField(max_length=128)
    default_timezone = models.CharField(max_length=64, blank=True)

    class Meta:
        ordering = ["code"]
        constraints = [
            models.CheckConstraint(
                condition=Q(code__regex=r"^[A-Z]{2,3}$"),
                name="country_code_upper_alpha_2_3",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.code} - {self.name}"


class CompetitionType(models.TextChoices):
    LEAGUE = "LEAGUE", "League"
    CUP = "CUP", "Cup"
    INTERNATIONAL = "INTERNATIONAL", "International"
    OTHER = "OTHER", "Other"


class Competition(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    country = models.ForeignKey(
        Country,
        on_delete=models.PROTECT,
        related_name="competitions",
        null=True,
        blank=True,
    )
    code = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=160)
    competition_type = models.CharField(max_length=24, choices=CompetitionType.choices)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]
        constraints = [
            models.CheckConstraint(
                condition=Q(competition_type__in=CompetitionType.values),
                name="competition_type_valid",
            ),
        ]

    def __str__(self) -> str:
        return self.name


class Season(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    competition = models.ForeignKey(
        Competition,
        on_delete=models.PROTECT,
        related_name="seasons",
    )
    label = models.CharField(max_length=32)
    start_date = models.DateField()
    end_date = models.DateField()

    class Meta:
        ordering = ["competition__code", "start_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["competition", "label"],
                name="season_unique_competition_label",
            ),
            models.CheckConstraint(
                condition=Q(start_date__lt=models.F("end_date")),
                name="season_start_before_end",
            ),
        ]
        indexes = [
            models.Index(fields=["competition", "start_date"], name="season_comp_start_idx"),
        ]

    def __str__(self) -> str:
        return f"{self.competition.code} {self.label}"
