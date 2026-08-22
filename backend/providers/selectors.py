from __future__ import annotations

from django.db.models import QuerySet

from providers.models import DataProvider, ProviderEntityMapping


def data_providers() -> QuerySet[DataProvider]:
    return DataProvider.objects.all()


def provider_entity_mappings() -> QuerySet[ProviderEntityMapping]:
    return ProviderEntityMapping.objects.select_related("provider")


def active_provider_entity_mappings() -> QuerySet[ProviderEntityMapping]:
    return provider_entity_mappings().filter(valid_to__isnull=True)
