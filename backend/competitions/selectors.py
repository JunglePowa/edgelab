from __future__ import annotations

from django.db.models import QuerySet

from competitions.models import Competition, Country, Season


def countries() -> QuerySet[Country]:
    return Country.objects.all()


def competitions() -> QuerySet[Competition]:
    return Competition.objects.select_related("country")


def seasons() -> QuerySet[Season]:
    return Season.objects.select_related("competition", "competition__country")
