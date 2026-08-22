from __future__ import annotations

from datetime import UTC, date, datetime
from decimal import Decimal

from competitions.models import Competition, CompetitionType, Country, Season
from competitions.services import create_competition, create_season
from matches.models import Match
from matches.services import create_match
from providers.models import (
    DataProvider,
    EntityType,
    MappingMethod,
    ProviderEntityMapping,
    ProviderStatus,
    ProviderType,
)
from providers.services import create_data_provider, create_provider_mapping
from teams.models import Team, TeamAlias
from teams.services import add_team_alias, create_team


def aware_datetime(
    year: int = 2026,
    month: int = 8,
    day: int = 18,
    hour: int = 12,
    minute: int = 0,
) -> datetime:
    return datetime(year, month, day, hour, minute, tzinfo=UTC)


def country(*, code: str = "ENG", name: str = "England") -> Country:
    country_obj, _created = Country.objects.get_or_create(
        code=code,
        defaults={"name": name, "default_timezone": "Europe/London"},
    )
    return country_obj


def competition(*, country_obj: Country | None = None, code: str = "EPL") -> Competition:
    return create_competition(
        code=code,
        name="Premier League",
        competition_type=CompetitionType.LEAGUE,
        country=country_obj or country(),
    )


def season(*, competition_obj: Competition | None = None, label: str = "2026/27") -> Season:
    return create_season(
        competition=competition_obj or competition(),
        label=label,
        start_date=date(2026, 8, 1),
        end_date=date(2027, 5, 31),
    )


def team(*, country_obj: Country | None = None, name: str = "Arsenal") -> Team:
    return create_team(
        canonical_name=name,
        country=country_obj or country(code="GB", name="Britain"),
    )


def data_provider(code: str = "FOOTBALL_DATA_UK") -> DataProvider:
    return create_data_provider(
        code=code,
        name=code.replace("_", " ").title(),
        provider_type=ProviderType.HISTORICAL_RESULTS,
        status=ProviderStatus.ACTIVE,
    )


def match() -> Match:
    country_obj = country()
    competition_obj = competition(country_obj=country_obj)
    season_obj = season(competition_obj=competition_obj)
    home_team = team(country_obj=country_obj, name="Arsenal")
    away_team = team(country_obj=country_obj, name="Chelsea")
    return create_match(
        competition=competition_obj,
        season=season_obj,
        home_team=home_team,
        away_team=away_team,
        kickoff_at=aware_datetime(),
    )


def mapped_team(
    *,
    provider: DataProvider | None = None,
    team_obj: Team | None = None,
    external_id: str = "arsenal",
) -> ProviderEntityMapping:
    target_team = team_obj or team(name="Arsenal")
    return create_provider_mapping(
        provider=provider or data_provider(),
        entity_type=EntityType.TEAM,
        external_id=external_id,
        internal_entity_id=target_team.id,
        mapping_method=MappingMethod.EXACT_ALIAS,
        confidence=Decimal("1.0000"),
    )


def alias_for_team(team_obj: Team, display_alias: str = "Arsenal FC") -> TeamAlias:
    return add_team_alias(team=team_obj, display_alias=display_alias)
