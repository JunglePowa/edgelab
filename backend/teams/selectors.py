from __future__ import annotations

from django.db.models import QuerySet

from teams.models import Team, TeamAlias


def teams() -> QuerySet[Team]:
    return Team.objects.select_related("country").prefetch_related("aliases")


def team_aliases() -> QuerySet[TeamAlias]:
    return TeamAlias.objects.select_related("team", "provider")
