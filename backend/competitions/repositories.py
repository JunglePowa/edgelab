from __future__ import annotations

import uuid

from competitions.models import Competition, Country, Season


def get_country(country_id: uuid.UUID) -> Country:
    return Country.objects.get(id=country_id)


def get_competition(competition_id: uuid.UUID) -> Competition:
    return Competition.objects.get(id=competition_id)


def get_season(season_id: uuid.UUID) -> Season:
    return Season.objects.get(id=season_id)
