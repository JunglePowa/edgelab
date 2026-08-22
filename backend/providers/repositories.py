from __future__ import annotations

import uuid

from providers.models import DataProvider, EntityType, ProviderEntityMapping


def get_provider(provider_id: uuid.UUID) -> DataProvider:
    return DataProvider.objects.get(id=provider_id)


def get_active_mapping(
    *,
    provider: DataProvider,
    entity_type: EntityType,
    external_id: str,
) -> ProviderEntityMapping:
    return ProviderEntityMapping.objects.get(
        provider=provider,
        entity_type=entity_type,
        external_id=external_id,
        valid_to__isnull=True,
    )
