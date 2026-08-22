from __future__ import annotations

from decimal import Decimal
from uuid import uuid4

import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.utils import timezone
from providers.models import (
    DataProvider,
    EntityType,
    MappingMethod,
    ProviderEntityMapping,
    ProviderType,
)
from providers.services import create_data_provider, create_provider_mapping

from tests import factories


@pytest.mark.django_db
def test_data_provider_code_is_unique() -> None:
    create_data_provider(code="CLUB_ELO", name="Club Elo", provider_type=ProviderType.RATINGS)

    with pytest.raises(IntegrityError):
        DataProvider.objects.create(
            code="CLUB_ELO",
            name="ClubElo",
            provider_type=ProviderType.RATINGS,
        )


@pytest.mark.django_db
def test_different_providers_can_map_to_same_internal_entity() -> None:
    team = factories.team(name="Arsenal")
    first_provider = factories.data_provider(code="FOOTBALL_DATA_UK")
    second_provider = factories.data_provider(code="FOOTBALL_DATA_ORG")

    first_mapping = create_provider_mapping(
        provider=first_provider,
        entity_type=EntityType.TEAM,
        external_id="arsenal",
        internal_entity_id=team.id,
        mapping_method=MappingMethod.EXACT_ALIAS,
        confidence=Decimal("1.0000"),
    )
    second_mapping = create_provider_mapping(
        provider=second_provider,
        entity_type=EntityType.TEAM,
        external_id="57",
        internal_entity_id=team.id,
        mapping_method=MappingMethod.EXACT_EXTERNAL_ID,
        confidence=Decimal("1.0000"),
    )

    assert first_mapping.internal_entity_id == second_mapping.internal_entity_id


@pytest.mark.django_db
def test_conflicting_active_external_mapping_is_rejected() -> None:
    provider = factories.data_provider()
    first_team = factories.team(name="Arsenal")
    second_team = factories.team(name="Chelsea")
    create_provider_mapping(
        provider=provider,
        entity_type=EntityType.TEAM,
        external_id="team-1",
        internal_entity_id=first_team.id,
        mapping_method=MappingMethod.EXACT_EXTERNAL_ID,
    )

    with pytest.raises(IntegrityError):
        ProviderEntityMapping.objects.create(
            provider=provider,
            entity_type=EntityType.TEAM,
            external_id="team-1",
            internal_entity_id=second_team.id,
            mapping_method=MappingMethod.EXACT_EXTERNAL_ID,
            valid_from=timezone.now(),
        )


@pytest.mark.django_db
def test_inactive_mapping_allows_new_active_mapping_version() -> None:
    provider = factories.data_provider()
    first_team = factories.team(name="Arsenal")
    second_team = factories.team(name="Chelsea")
    ProviderEntityMapping.objects.create(
        provider=provider,
        entity_type=EntityType.TEAM,
        external_id="team-1",
        internal_entity_id=first_team.id,
        mapping_method=MappingMethod.EXACT_EXTERNAL_ID,
        valid_from=factories.aware_datetime(hour=10),
        valid_to=factories.aware_datetime(hour=11),
    )

    mapping = create_provider_mapping(
        provider=provider,
        entity_type=EntityType.TEAM,
        external_id="team-1",
        internal_entity_id=second_team.id,
        mapping_method=MappingMethod.MANUAL,
        confidence=Decimal("0.9000"),
    )

    assert mapping.internal_entity_id == second_team.id


@pytest.mark.django_db
def test_mapping_confidence_is_checked_at_database_level() -> None:
    provider = factories.data_provider()
    team = factories.team()

    with pytest.raises(IntegrityError):
        ProviderEntityMapping.objects.create(
            provider=provider,
            entity_type=EntityType.TEAM,
            external_id="team-2",
            internal_entity_id=team.id,
            mapping_method=MappingMethod.MANUAL,
            confidence=Decimal("1.5000"),
            valid_from=timezone.now(),
        )


@pytest.mark.django_db
def test_mapping_service_rejects_missing_internal_entity() -> None:
    provider = factories.data_provider()

    with pytest.raises(ValidationError):
        create_provider_mapping(
            provider=provider,
            entity_type=EntityType.TEAM,
            external_id="missing-team",
            internal_entity_id=uuid4(),
            mapping_method=MappingMethod.MANUAL,
        )
