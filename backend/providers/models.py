from __future__ import annotations

import uuid
from decimal import Decimal

from competitions.models import TimestampedModel
from django.db import models
from django.db.models import Q


class ProviderType(models.TextChoices):
    HISTORICAL_RESULTS = "HISTORICAL_RESULTS", "Historical results"
    FIXTURES = "FIXTURES", "Fixtures"
    RATINGS = "RATINGS", "Ratings"
    WEATHER = "WEATHER", "Weather"
    GEOCODING = "GEOCODING", "Geocoding"
    OTHER = "OTHER", "Other"


class ProviderStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    DEGRADED = "DEGRADED", "Degraded"
    DISABLED = "DISABLED", "Disabled"
    RETIRED = "RETIRED", "Retired"


class EntityType(models.TextChoices):
    COUNTRY = "COUNTRY", "Country"
    COMPETITION = "COMPETITION", "Competition"
    SEASON = "SEASON", "Season"
    TEAM = "TEAM", "Team"
    MATCH = "MATCH", "Match"


class MappingMethod(models.TextChoices):
    EXACT_EXTERNAL_ID = "EXACT_EXTERNAL_ID", "Exact external id"
    EXACT_ALIAS = "EXACT_ALIAS", "Exact alias"
    DETERMINISTIC = "DETERMINISTIC", "Deterministic"
    FUZZY_REVIEWED = "FUZZY_REVIEWED", "Fuzzy reviewed"
    MANUAL = "MANUAL", "Manual"
    REJECTED = "REJECTED", "Rejected"


class DataProvider(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=40, unique=True)
    name = models.CharField(max_length=120)
    provider_type = models.CharField(max_length=24, choices=ProviderType.choices)
    status = models.CharField(
        max_length=20,
        choices=ProviderStatus.choices,
        default=ProviderStatus.ACTIVE,
    )
    terms_reviewed_at = models.DateTimeField(null=True, blank=True)
    attribution_text = models.TextField(blank=True)
    description = models.TextField(blank=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["code"]
        constraints = [
            models.CheckConstraint(
                condition=Q(provider_type__in=ProviderType.values),
                name="provider_type_valid",
            ),
            models.CheckConstraint(
                condition=Q(status__in=ProviderStatus.values),
                name="provider_status_valid",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.code} - {self.name}"


class ProviderEntityMapping(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    provider = models.ForeignKey(
        DataProvider,
        on_delete=models.PROTECT,
        related_name="entity_mappings",
    )
    entity_type = models.CharField(max_length=40, choices=EntityType.choices)
    external_id = models.CharField(max_length=256)
    internal_entity_id = models.UUIDField()
    mapping_method = models.CharField(max_length=24, choices=MappingMethod.choices)
    confidence = models.DecimalField(max_digits=5, decimal_places=4, null=True, blank=True)
    valid_from = models.DateTimeField()
    valid_to = models.DateTimeField(null=True, blank=True)
    needs_review = models.BooleanField(default=False)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    reviewer_notes = models.TextField(blank=True)

    class Meta:
        ordering = ["provider__code", "entity_type", "external_id", "valid_from"]
        constraints = [
            models.UniqueConstraint(
                fields=["provider", "entity_type", "external_id", "valid_from"],
                name="provider_mapping_unique_version",
            ),
            models.UniqueConstraint(
                fields=["provider", "entity_type", "external_id"],
                condition=Q(valid_to__isnull=True),
                name="provider_mapping_unique_active_external",
            ),
            models.CheckConstraint(
                condition=Q(entity_type__in=EntityType.values),
                name="provider_mapping_entity_type_valid",
            ),
            models.CheckConstraint(
                condition=Q(mapping_method__in=MappingMethod.values),
                name="provider_mapping_method_valid",
            ),
            models.CheckConstraint(
                condition=Q(confidence__isnull=True)
                | (Q(confidence__gte=Decimal("0")) & Q(confidence__lte=Decimal("1"))),
                name="provider_mapping_confidence_0_1",
            ),
            models.CheckConstraint(
                condition=Q(valid_to__isnull=True) | Q(valid_from__lt=models.F("valid_to")),
                name="provider_mapping_valid_window",
            ),
        ]
        indexes = [
            models.Index(
                fields=["entity_type", "internal_entity_id"],
                name="provider_mapping_internal_idx",
            ),
            models.Index(fields=["needs_review"], name="provider_mapping_review_idx"),
        ]

    @property
    def is_active(self) -> bool:
        return self.valid_to is None

    def __str__(self) -> str:
        return f"{self.provider.code}:{self.entity_type}:{self.external_id}"
