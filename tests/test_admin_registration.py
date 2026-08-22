from __future__ import annotations

from competitions.models import Competition, Country, Season
from django.contrib import admin
from matches.models import Match, MatchParticipant, MatchResult, MatchStatusHistory
from providers.models import DataProvider, ProviderEntityMapping
from teams.models import Team, TeamAlias


def test_phase_01_models_are_registered_in_admin() -> None:
    for model in (
        Country,
        Competition,
        Season,
        Team,
        TeamAlias,
        Match,
        MatchParticipant,
        MatchResult,
        MatchStatusHistory,
        DataProvider,
        ProviderEntityMapping,
    ):
        assert model in admin.site._registry
