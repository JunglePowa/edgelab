from __future__ import annotations

import uuid
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from providers.models import (
    DataProvider,
    EntityType,
    MappingMethod,
    ProviderEntityMapping,
    ProviderStatus,
    ProviderType,
)


def _internal_entity_exists(*, entity_type: str, internal_entity_id: uuid.UUID) -> bool:
    if entity_type == EntityType.COUNTRY:
        from competitions.models import Country

        return Country.objects.filter(id=internal_entity_id).exists()
    if entity_type == EntityType.COMPETITION:
        from competitions.models import Competition

        return Competition.objects.filter(id=internal_entity_id).exists()
    if entity_type == EntityType.SEASON:
        from competitions.models import Season

        return Season.objects.filter(id=internal_entity_id).exists()
    if entity_type == EntityType.TEAM:
        from teams.models import Team

        return Team.objects.filter(id=internal_entity_id).exists()
    if entity_type == EntityType.MATCH:
        from matches.models import Match

        return Match.objects.filter(id=internal_entity_id).exists()
    return False


@transaction.atomic
def create_data_provider(
    *,
    code: str,
    name: str,
    provider_type: str = ProviderType.OTHER,
    status: str = ProviderStatus.ACTIVE,
    attribution_text: str = "",
    description: str = "",
) -> DataProvider:
    provider = DataProvider(
        code=code.upper(),
        name=name,
        provider_type=provider_type,
        status=status,
        attribution_text=attribution_text,
        description=description,
    )
    provider.full_clean()
    provider.save()
    return provider


@transaction.atomic
def create_provider_mapping(
    *,
    provider: DataProvider,
    entity_type: str | EntityType,
    external_id: str,
    internal_entity_id: uuid.UUID,
    mapping_method: str | MappingMethod = MappingMethod.DETERMINISTIC,
    confidence: Decimal | None = None,
    needs_review: bool = False,
) -> ProviderEntityMapping:
    entity_type_value = str(entity_type)
    if not _internal_entity_exists(
        entity_type=entity_type_value,
        internal_entity_id=internal_entity_id,
    ):
        raise ValidationError("Provider mapping internal entity does not exist.")

    mapping = ProviderEntityMapping(
        provider=provider,
        entity_type=entity_type_value,
        external_id=external_id,
        internal_entity_id=internal_entity_id,
        mapping_method=str(mapping_method),
        confidence=confidence,
        valid_from=timezone.now(),
        needs_review=needs_review,
    )
    mapping.full_clean()
    mapping.save()
    return mapping
