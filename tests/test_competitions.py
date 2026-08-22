from __future__ import annotations

from datetime import date

import pytest
from competitions.models import Competition, CompetitionType, Country, Season
from competitions.services import create_season
from django.core.exceptions import ValidationError
from django.db import IntegrityError

from tests import factories


@pytest.mark.django_db
def test_country_competition_season_can_be_created() -> None:
    country = factories.country(code="ESP", name="Spain")
    competition = factories.competition(country_obj=country, code="LL")
    season = factories.season(competition_obj=competition, label="2026/27")

    assert country.code == "ESP"
    assert competition.country == country
    assert season.competition == competition


@pytest.mark.django_db
def test_country_code_is_unique_at_database_level() -> None:
    Country.objects.create(code="ITA", name="Italy")

    with pytest.raises(IntegrityError):
        Country.objects.create(code="ITA", name="Italia")


@pytest.mark.django_db
def test_competition_code_is_unique_at_database_level() -> None:
    country = factories.country()
    Competition.objects.create(
        code="EPL",
        name="Premier League",
        country=country,
        competition_type=CompetitionType.LEAGUE,
    )

    with pytest.raises(IntegrityError):
        Competition.objects.create(
            code="EPL",
            name="English Premier League",
            country=country,
            competition_type=CompetitionType.LEAGUE,
        )


@pytest.mark.django_db
def test_invalid_season_dates_fail_before_write() -> None:
    competition = factories.competition()

    with pytest.raises(ValidationError):
        create_season(
            competition=competition,
            label="bad",
            start_date=date(2027, 5, 31),
            end_date=date(2026, 8, 1),
        )


@pytest.mark.django_db
def test_invalid_season_dates_fail_at_database_level() -> None:
    competition = factories.competition()

    with pytest.raises(IntegrityError):
        Season.objects.create(
            competition=competition,
            label="bad",
            start_date=date(2027, 5, 31),
            end_date=date(2026, 8, 1),
        )


@pytest.mark.django_db
def test_season_label_is_unique_inside_competition() -> None:
    competition = factories.competition()
    factories.season(competition_obj=competition, label="2026/27")

    with pytest.raises(IntegrityError):
        Season.objects.create(
            competition=competition,
            label="2026/27",
            start_date=date(2026, 8, 1),
            end_date=date(2027, 5, 31),
        )
