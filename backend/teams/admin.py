from __future__ import annotations

from django.contrib import admin

from teams.models import Team, TeamAlias


class TeamAliasInline(admin.TabularInline):
    model = TeamAlias
    extra = 0
    fields = ("display_alias", "normalized_alias", "provider")


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ("canonical_name", "short_name", "country", "active", "updated_at")
    search_fields = ("canonical_name", "short_name", "aliases__display_alias")
    list_filter = ("active", "country")
    inlines = [TeamAliasInline]


@admin.register(TeamAlias)
class TeamAliasAdmin(admin.ModelAdmin):
    list_display = ("display_alias", "normalized_alias", "team", "provider")
    search_fields = ("display_alias", "normalized_alias", "team__canonical_name", "provider__code")
    list_filter = ("provider",)
