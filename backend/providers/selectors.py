from __future__ import annotations

from django.db.models import QuerySet

from providers.models import (
    DataProvider,
    ImportBatch,
    ImportError,
    ImportItem,
    ProviderEntityMapping,
)


def data_providers() -> QuerySet[DataProvider]:
    return DataProvider.objects.all()


def provider_entity_mappings() -> QuerySet[ProviderEntityMapping]:
    return ProviderEntityMapping.objects.select_related("provider")


def active_provider_entity_mappings() -> QuerySet[ProviderEntityMapping]:
    return provider_entity_mappings().filter(valid_to__isnull=True)


def import_batches() -> QuerySet[ImportBatch]:
    return ImportBatch.objects.select_related("provider", "raw_payload")


def import_items() -> QuerySet[ImportItem]:
    return ImportItem.objects.select_related("batch", "resolved_match")


def import_errors() -> QuerySet[ImportError]:
    return ImportError.objects.select_related("batch", "item")
