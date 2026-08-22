from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any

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


class ImportMode(models.TextChoices):
    VALIDATE_ONLY = "VALIDATE_ONLY", "Validate only"
    DRY_RUN = "DRY_RUN", "Dry run"
    UPSERT = "UPSERT", "Upsert"
    REPROCESS_RAW = "REPROCESS_RAW", "Reprocess raw"


class ImportBatchStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    RUNNING = "RUNNING", "Running"
    SUCCESS = "SUCCESS", "Success"
    PARTIAL = "PARTIAL", "Partial"
    FAILED = "FAILED", "Failed"
    QUARANTINED = "QUARANTINED", "Quarantined"


class ImportItemStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    IMPORTED = "IMPORTED", "Imported"
    UPDATED = "UPDATED", "Updated"
    SKIPPED = "SKIPPED", "Skipped"
    QUARANTINED = "QUARANTINED", "Quarantined"
    FAILED = "FAILED", "Failed"


class ImportErrorCode(models.TextChoices):
    INVALID_FILE = "INVALID_FILE", "Invalid file"
    MISSING_REQUIRED_COLUMN = "MISSING_REQUIRED_COLUMN", "Missing required column"
    INVALID_DATE = "INVALID_DATE", "Invalid date"
    INVALID_SCORE = "INVALID_SCORE", "Invalid score"
    INVALID_ODDS = "INVALID_ODDS", "Invalid odds"
    UNSUPPORTED_COMPETITION = "UNSUPPORTED_COMPETITION", "Unsupported competition"
    UNKNOWN_TEAM = "UNKNOWN_TEAM", "Unknown team"
    AMBIGUOUS_TEAM = "AMBIGUOUS_TEAM", "Ambiguous team"
    DUPLICATE_MATCH = "DUPLICATE_MATCH", "Duplicate match"
    MAPPING_CONFLICT = "MAPPING_CONFLICT", "Mapping conflict"
    RESULT_CONFLICT = "RESULT_CONFLICT", "Result conflict"
    SCHEMA_DRIFT = "SCHEMA_DRIFT", "Schema drift"
    INTERNAL_ERROR = "INTERNAL_ERROR", "Internal error"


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


class RawPayload(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    provider = models.ForeignKey(
        DataProvider,
        on_delete=models.PROTECT,
        related_name="raw_payloads",
    )
    source_reference = models.TextField()
    storage_uri = models.TextField()
    original_filename = models.CharField(max_length=255)
    content_type = models.CharField(max_length=120, blank=True)
    checksum = models.CharField(max_length=64)
    received_at = models.DateTimeField()
    size_bytes = models.BigIntegerField()
    parser_version = models.CharField(max_length=64)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-received_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["provider", "checksum"],
                name="raw_payload_unique_provider_checksum",
            ),
            models.CheckConstraint(
                condition=Q(size_bytes__gte=0), name="raw_payload_size_nonnegative"
            ),
        ]
        indexes = [
            models.Index(fields=["provider", "received_at"], name="raw_payload_provider_recv_idx"),
            models.Index(fields=["checksum"], name="raw_payload_checksum_idx"),
        ]

    def __str__(self) -> str:
        return f"{self.provider.code}:{self.checksum[:12]}"

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.pk and RawPayload.objects.filter(pk=self.pk).exists():
            msg = "RawPayload is immutable after creation."
            raise ValueError(msg)
        super().save(*args, **kwargs)


class ImportBatch(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    provider = models.ForeignKey(
        DataProvider,
        on_delete=models.PROTECT,
        related_name="import_batches",
    )
    raw_payload = models.ForeignKey(
        RawPayload,
        on_delete=models.PROTECT,
        related_name="import_batches",
    )
    import_mode = models.CharField(max_length=24, choices=ImportMode.choices)
    parser_version = models.CharField(max_length=64)
    mapping_version = models.CharField(max_length=32)
    status = models.CharField(
        max_length=20,
        choices=ImportBatchStatus.choices,
        default=ImportBatchStatus.PENDING,
    )
    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    total_rows = models.PositiveIntegerField(default=0)
    parsed_rows = models.PositiveIntegerField(default=0)
    imported_count = models.PositiveIntegerField(default=0)
    updated_count = models.PositiveIntegerField(default=0)
    skipped_count = models.PositiveIntegerField(default=0)
    quarantined_count = models.PositiveIntegerField(default=0)
    failed_count = models.PositiveIntegerField(default=0)
    unknown_teams_count = models.PositiveIntegerField(default=0)
    duplicate_candidates_count = models.PositiveIntegerField(default=0)
    error_summary = models.JSONField(default=dict, blank=True)
    report = models.JSONField(default=dict, blank=True)
    summary = models.TextField(blank=True)
    configuration_hash = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "raw_payload",
                    "parser_version",
                    "mapping_version",
                    "import_mode",
                    "configuration_hash",
                ],
                name="import_batch_unique_payload_versions_mode",
            ),
            models.CheckConstraint(
                condition=Q(import_mode__in=ImportMode.values),
                name="import_batch_mode_valid",
            ),
            models.CheckConstraint(
                condition=Q(status__in=ImportBatchStatus.values),
                name="import_batch_status_valid",
            ),
        ]
        indexes = [
            models.Index(fields=["provider", "-created_at"], name="imp_batch_provider_created_idx"),
            models.Index(fields=["status", "-created_at"], name="imp_batch_status_created_idx"),
        ]

    def __str__(self) -> str:
        return f"{self.provider.code}:{self.import_mode}:{self.status}"

    @property
    def is_finished(self) -> bool:
        return self.status in {
            ImportBatchStatus.SUCCESS,
            ImportBatchStatus.PARTIAL,
            ImportBatchStatus.FAILED,
            ImportBatchStatus.QUARANTINED,
        }


class ImportItem(models.Model):
    id = models.BigAutoField(primary_key=True)
    batch = models.ForeignKey(ImportBatch, on_delete=models.CASCADE, related_name="items")
    source_row_number = models.PositiveIntegerField()
    raw_row = models.JSONField(default=dict)
    raw_row_hash = models.CharField(max_length=64)
    status = models.CharField(
        max_length=20,
        choices=ImportItemStatus.choices,
        default=ImportItemStatus.PENDING,
    )
    resolved_match = models.ForeignKey(
        "matches.Match",
        on_delete=models.PROTECT,
        related_name="import_items",
        null=True,
        blank=True,
    )
    resolution_metadata = models.JSONField(default=dict, blank=True)
    parsed_values = models.JSONField(default=dict, blank=True)
    error_reference = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["batch", "source_row_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["batch", "source_row_number"],
                name="import_item_unique_batch_row",
            ),
            models.CheckConstraint(
                condition=Q(status__in=ImportItemStatus.values),
                name="import_item_status_valid",
            ),
        ]
        indexes = [
            models.Index(fields=["batch", "status"], name="import_item_batch_status_idx"),
            models.Index(fields=["resolved_match"], name="import_item_match_idx"),
            models.Index(fields=["source_row_number"], name="import_item_source_row_idx"),
        ]

    def __str__(self) -> str:
        return f"{self.batch_id}:{self.source_row_number}:{self.status}"


class ImportError(models.Model):
    id = models.BigAutoField(primary_key=True)
    batch = models.ForeignKey(ImportBatch, on_delete=models.CASCADE, related_name="errors")
    item = models.ForeignKey(
        ImportItem,
        on_delete=models.CASCADE,
        related_name="errors",
        null=True,
        blank=True,
    )
    code = models.CharField(max_length=40, choices=ImportErrorCode.choices)
    message = models.TextField()
    field = models.CharField(max_length=80, blank=True)
    raw_value = models.TextField(blank=True)
    recoverable = models.BooleanField(default=True)
    details = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["batch", "created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(code__in=ImportErrorCode.values),
                name="import_error_code_valid",
            ),
        ]
        indexes = [
            models.Index(fields=["batch", "code"], name="import_error_batch_code_idx"),
            models.Index(fields=["code", "created_at"], name="import_error_code_created_idx"),
        ]

    def __str__(self) -> str:
        return f"{self.code}:{self.message[:80]}"
