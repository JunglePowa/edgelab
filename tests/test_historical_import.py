from __future__ import annotations

from pathlib import Path

import pytest
from django.core.management import call_command
from django.test import override_settings
from matches.models import Match, MatchResult
from providers.adapters.football_data_uk import parse_csv_file
from providers.importers import ImportRequest, import_football_data_file
from providers.models import (
    DataProvider,
    ImportBatchStatus,
    ImportErrorCode,
    ImportItemStatus,
    ImportMode,
    RawPayload,
)
from teams.services import add_team_alias

from tests import factories


def _write_csv(path: Path, rows: list[str]) -> Path:
    path.write_text(
        "\n".join(["Date,HomeTeam,AwayTeam,FTHG,FTAG,Avg>2.5", *rows]) + "\n",
        encoding="utf-8",
    )
    return path


def _setup_domain() -> tuple[DataProvider, str, str]:
    country = factories.country()
    competition = factories.competition(country_obj=country, code="EPL")
    season = factories.season(competition_obj=competition, label="2026/27")
    provider = factories.data_provider(code="FOOTBALL_DATA_UK")
    arsenal = factories.team(country_obj=country, name="Arsenal")
    chelsea = factories.team(country_obj=country, name="Chelsea")
    add_team_alias(team=arsenal, provider=provider, display_alias="Arsenal")
    add_team_alias(team=chelsea, provider=provider, display_alias="Chelsea")
    return provider, competition.code, season.label


def _request(csv_path: Path, competition: str, season: str, mode: str = "upsert") -> ImportRequest:
    return ImportRequest(
        file_path=csv_path,
        provider_code="FOOTBALL_DATA_UK",
        competition_code=competition,
        season_label=season,
        mode=mode,
        mapping_version="v1",
    )


def test_adapter_reports_missing_required_columns(tmp_path: Path) -> None:
    csv_path = tmp_path / "bad.csv"
    csv_path.write_text("Date,HomeTeam,AwayTeam,FTHG\n18/08/2026,Arsenal,Chelsea,2\n")

    result = parse_csv_file(csv_path)

    assert result.rows == []
    assert result.errors[0].code == ImportErrorCode.MISSING_REQUIRED_COLUMN
    assert result.errors[0].recoverable is False


def test_adapter_parses_provider_dto_and_optional_values(tmp_path: Path) -> None:
    csv_path = _write_csv(tmp_path / "epl.csv", ["18/08/2026,Arsenal,Chelsea,2,1,1.95"])

    result = parse_csv_file(csv_path)

    assert result.errors == []
    assert len(result.rows) == 1
    dto = result.rows[0]
    assert dto.home_team_name == "Arsenal"
    assert dto.away_goals == 1
    assert dto.optional_values == {
        "Avg>2.5": "1.95",
        "Avg<2.5": None,
        "AvgC>2.5": None,
        "AvgC<2.5": None,
    }


@pytest.mark.django_db
def test_import_quarantines_unresolved_team(tmp_path: Path) -> None:
    _provider, competition, season = _setup_domain()
    csv_path = _write_csv(tmp_path / "epl.csv", ["18/08/2026,Unknown,Chelsea,2,1,"])

    with override_settings(RAW_PAYLOAD_STORAGE_DIR=tmp_path / "raw"):
        batch = import_football_data_file(_request(csv_path, competition, season))

    assert batch.status == ImportBatchStatus.QUARANTINED
    assert batch.quarantined_count == 1
    assert batch.errors.get().code == ImportErrorCode.UNKNOWN_TEAM
    assert Match.objects.count() == 0


@pytest.mark.django_db
def test_upsert_imports_match_result_and_is_idempotent(tmp_path: Path) -> None:
    _provider, competition, season = _setup_domain()
    csv_path = _write_csv(tmp_path / "epl.csv", ["18/08/2026,Arsenal,Chelsea,2,1,"])

    with override_settings(RAW_PAYLOAD_STORAGE_DIR=tmp_path / "raw"):
        first_batch = import_football_data_file(_request(csv_path, competition, season))
        second_batch = import_football_data_file(_request(csv_path, competition, season))

    assert first_batch.id == second_batch.id
    assert first_batch.status == ImportBatchStatus.SUCCESS
    assert first_batch.imported_count == 1
    assert Match.objects.count() == 1
    assert MatchResult.objects.count() == 1
    assert RawPayload.objects.count() == 1


@pytest.mark.django_db
def test_conflicting_result_is_quarantined_without_second_result(tmp_path: Path) -> None:
    _provider, competition, season = _setup_domain()
    first_csv = _write_csv(tmp_path / "first.csv", ["18/08/2026,Arsenal,Chelsea,2,1,"])
    second_csv = _write_csv(tmp_path / "second.csv", ["18/08/2026,Arsenal,Chelsea,3,1,"])

    with override_settings(RAW_PAYLOAD_STORAGE_DIR=tmp_path / "raw"):
        import_football_data_file(_request(first_csv, competition, season))
        conflict_batch = import_football_data_file(_request(second_csv, competition, season))

    assert conflict_batch.status == ImportBatchStatus.QUARANTINED
    assert conflict_batch.errors.get().code == ImportErrorCode.RESULT_CONFLICT
    assert Match.objects.count() == 1
    assert MatchResult.objects.count() == 1


@pytest.mark.django_db
def test_validate_mode_does_not_create_domain_match(tmp_path: Path) -> None:
    _provider, competition, season = _setup_domain()
    csv_path = _write_csv(tmp_path / "epl.csv", ["18/08/2026,Arsenal,Chelsea,2,1,"])

    with override_settings(RAW_PAYLOAD_STORAGE_DIR=tmp_path / "raw"):
        batch = import_football_data_file(_request(csv_path, competition, season, mode="validate"))

    assert batch.import_mode == ImportMode.VALIDATE_ONLY
    assert batch.status == ImportBatchStatus.SUCCESS
    assert batch.items.get().status == ImportItemStatus.SKIPPED
    assert Match.objects.count() == 0


@pytest.mark.django_db
def test_import_command_is_thin_wrapper(tmp_path: Path) -> None:
    _provider, competition, season = _setup_domain()
    csv_path = _write_csv(tmp_path / "epl.csv", ["18/08/2026,Arsenal,Chelsea,2,1,"])

    with override_settings(RAW_PAYLOAD_STORAGE_DIR=tmp_path / "raw"):
        call_command(
            "import_football_data",
            csv_path,
            "--competition",
            competition,
            "--season",
            season,
            "--mode",
            "dry-run",
        )

    assert Match.objects.count() == 0
    assert RawPayload.objects.count() == 1
