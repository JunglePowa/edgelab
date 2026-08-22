from __future__ import annotations

from django.contrib import admin

from matches.models import Match, MatchParticipant, MatchResult, MatchStatusHistory


class MatchParticipantInline(admin.TabularInline):
    model = MatchParticipant
    extra = 0
    fields = ("team", "role")


class MatchStatusHistoryInline(admin.TabularInline):
    model = MatchStatusHistory
    extra = 0
    fields = ("status", "kickoff_at", "observed_at", "provider")
    readonly_fields = ("created_at", "updated_at")


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = (
        "current_kickoff_at",
        "competition",
        "season",
        "home_team",
        "away_team",
        "status",
    )
    search_fields = (
        "competition__code",
        "competition__name",
        "season__label",
        "home_team__canonical_name",
        "away_team__canonical_name",
    )
    list_filter = ("status", "competition", "season", "neutral_venue")
    inlines = [MatchParticipantInline, MatchStatusHistoryInline]


@admin.register(MatchResult)
class MatchResultAdmin(admin.ModelAdmin):
    list_display = ("match", "home_goals", "away_goals", "settlement_status", "confirmed_at")
    search_fields = ("match__home_team__canonical_name", "match__away_team__canonical_name")
    list_filter = ("settlement_status", "confirmed_at")


@admin.register(MatchParticipant)
class MatchParticipantAdmin(admin.ModelAdmin):
    list_display = ("match", "team", "role")
    search_fields = ("team__canonical_name", "match__home_team__canonical_name")
    list_filter = ("role",)


@admin.register(MatchStatusHistory)
class MatchStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ("match", "status", "kickoff_at", "observed_at", "provider")
    search_fields = ("match__home_team__canonical_name", "match__away_team__canonical_name")
    list_filter = ("status", "provider", "observed_at")
