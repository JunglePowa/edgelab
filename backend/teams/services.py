from __future__ import annotations

from competitions.models import Country
from django.db import transaction
from providers.models import DataProvider

from teams.models import Team, TeamAlias


def normalize_alias(value: str) -> str:
    return " ".join(value.strip().casefold().split())


@transaction.atomic
def create_team(
    *,
    canonical_name: str,
    country: Country | None = None,
    short_name: str = "",
    founded_year: int | None = None,
) -> Team:
    team = Team(
        canonical_name=canonical_name,
        country=country,
        short_name=short_name,
        founded_year=founded_year,
    )
    team.full_clean()
    team.save()
    return team


@transaction.atomic
def add_team_alias(
    *,
    team: Team,
    display_alias: str,
    provider: DataProvider | None = None,
) -> TeamAlias:
    alias = TeamAlias(
        team=team,
        display_alias=display_alias,
        normalized_alias=normalize_alias(display_alias),
        provider=provider,
    )
    alias.full_clean()
    alias.save()
    return alias
