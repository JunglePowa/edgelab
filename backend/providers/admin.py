from __future__ import annotations

from django.contrib import admin

from providers.models import (
    DataProvider,
    ImportBatch,
    ImportError,
    ImportItem,
    ProviderEntityMapping,
    RawPayload,
)


@admin.register(DataProvider)
class DataProviderAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "provider_type", "status", "terms_reviewed_at", "updated_at")
    search_fields = ("code", "name", "description", "attribution_text")
    list_filter = ("provider_type", "status")


@admin.register(ProviderEntityMapping)
class ProviderEntityMappingAdmin(admin.ModelAdmin):
    list_display = (
        "provider",
        "entity_type",
        "external_id",
        "internal_entity_id",
        "mapping_method",
        "confidence",
        "needs_review",
        "valid_from",
        "valid_to",
    )
    search_fields = ("provider__code", "entity_type", "external_id", "internal_entity_id")
    list_filter = ("provider", "entity_type", "mapping_method", "needs_review")
    readonly_fields = ("created_at", "updated_at")


@admin.register(RawPayload)
class RawPayloadAdmin(admin.ModelAdmin):
    list_display = ("provider", "original_filename", "checksum", "received_at", "size_bytes")
    search_fields = ("provider__code", "original_filename", "checksum", "source_reference")
    list_filter = ("provider", "content_type", "parser_version")
    readonly_fields = (
        "id",
        "provider",
        "source_reference",
        "storage_uri",
        "original_filename",
        "content_type",
        "checksum",
        "received_at",
        "size_bytes",
        "parser_version",
        "metadata",
        "created_at",
    )


@admin.register(ImportBatch)
class ImportBatchAdmin(admin.ModelAdmin):
    list_display = (
        "provider",
        "import_mode",
        "mapping_version",
        "status",
        "total_rows",
        "imported_count",
        "quarantined_count",
        "failed_count",
        "created_at",
    )
    search_fields = ("provider__code", "raw_payload__checksum", "configuration_hash")
    list_filter = ("provider", "import_mode", "status", "mapping_version")
    readonly_fields = ("id", "created_at", "started_at", "finished_at")


@admin.register(ImportItem)
class ImportItemAdmin(admin.ModelAdmin):
    list_display = ("batch", "source_row_number", "status", "resolved_match", "created_at")
    search_fields = ("batch__id", "raw_row_hash", "error_reference")
    list_filter = ("status", "batch__provider")
    readonly_fields = ("created_at",)


@admin.register(ImportError)
class ImportErrorAdmin(admin.ModelAdmin):
    list_display = ("batch", "item", "code", "field", "recoverable", "created_at")
    search_fields = ("message", "raw_value", "batch__id")
    list_filter = ("code", "recoverable", "batch__provider")
    readonly_fields = ("created_at",)
