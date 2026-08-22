from __future__ import annotations

from datetime import date

from django.core.exceptions import ValidationError
from django.db import transaction

from competitions.models import Competition, CompetitionType, Country, Season


@transaction.atomic
def create_country(*, code: str, name: str, default_timezone: str = "") -> Country:
    country = Country(code=code.upper(), name=name, default_timezone=default_timezone)
    country.full_clean()
    country.save()
    return country


@transaction.atomic
def create_competition(
    *,
    code: str,
    name: str,
    competition_type: str = CompetitionType.LEAGUE,
    country: Country | None = None,
) -> Competition:
    competition = Competition(
        code=code.upper(),
        name=name,
        competition_type=competition_type,
        country=country,
    )
    competition.full_clean()
    competition.save()
    return competition


@transaction.atomic
def create_season(
    *,
    competition: Competition,
    label: str,
    start_date: date,
    end_date: date,
) -> Season:
    if start_date >= end_date:
        raise ValidationError("Season start_date must be before end_date.")
    season = Season(
        competition=competition,
        label=label,
        start_date=start_date,
        end_date=end_date,
    )
    season.full_clean()
    season.save()
    return season
