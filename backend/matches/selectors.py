from __future__ import annotations

from django.db.models import Q, QuerySet
from teams.models import Team

from matches.models import Match, MatchStatus


def matches() -> QuerySet[Match]:
    return Match.objects.select_related(
        "competition",
        "season",
        "home_team",
        "away_team",
    ).prefetch_related("participants", "status_history")


def finished_matches_for_team(team: Team) -> QuerySet[Match]:
    return matches().filter(Q(home_team=team) | Q(away_team=team), status=MatchStatus.FINISHED)
