from __future__ import annotations

from django.contrib import admin

from providers.models import DataProvider, ProviderEntityMapping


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
