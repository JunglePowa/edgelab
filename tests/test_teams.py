from __future__ import annotations

import pytest
from django.db import IntegrityError
from teams.models import TeamAlias
from teams.services import add_team_alias

from tests import factories


@pytest.mark.django_db
def test_team_aliases_are_normalized() -> None:
    team = factories.team(name="Arsenal")
    alias = add_team_alias(team=team, display_alias="  Arsenal   FC  ")

    assert alias.display_alias == "  Arsenal   FC  "
    assert alias.normalized_alias == "arsenal fc"


@pytest.mark.django_db
def test_same_global_alias_can_belong_to_different_teams() -> None:
    first = factories.team(name="Arsenal")
    second = factories.team(name="Chelsea")
    add_team_alias(team=first, display_alias="Arsenal FC")

    alias = add_team_alias(team=second, display_alias="Arsenal FC")

    assert alias.team == second


@pytest.mark.django_db
def test_global_team_alias_duplicates_are_rejected_inside_same_team() -> None:
    team = factories.team(name="Arsenal")
    add_team_alias(team=team, display_alias="Arsenal FC")

    with pytest.raises(IntegrityError):
        TeamAlias.objects.create(
            team=team,
            display_alias="ARSENAL FC",
            normalized_alias="arsenal fc",
        )


@pytest.mark.django_db
def test_same_provider_alias_can_belong_to_different_teams() -> None:
    provider = factories.data_provider()
    first = factories.team(name="Arsenal")
    second = factories.team(name="Chelsea")
    add_team_alias(team=first, display_alias="Arsenal FC", provider=provider)

    alias = add_team_alias(team=second, display_alias="Arsenal FC", provider=provider)

    assert alias.team == second


@pytest.mark.django_db
def test_provider_scoped_team_alias_duplicates_are_rejected_inside_same_team() -> None:
    provider = factories.data_provider()
    team = factories.team(name="Arsenal")
    add_team_alias(team=team, display_alias="Arsenal FC", provider=provider)

    with pytest.raises(IntegrityError):
        TeamAlias.objects.create(
            team=team,
            display_alias="Arsenal FC",
            normalized_alias="arsenal fc",
            provider=provider,
        )
