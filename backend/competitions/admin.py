from __future__ import annotations

from django.contrib import admin

from competitions.models import Competition, Country, Season


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "default_timezone", "created_at", "updated_at")
    search_fields = ("code", "name")
    list_filter = ("default_timezone",)


@admin.register(Competition)
class CompetitionAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "country", "competition_type", "active")
    search_fields = ("code", "name", "country__name")
    list_filter = ("competition_type", "active", "country")


@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    list_display = ("label", "competition", "start_date", "end_date")
    search_fields = ("label", "competition__code", "competition__name")
    list_filter = ("competition", "start_date")
