from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

from providers.models import ImportErrorCode

PARSER_VERSION = "football-data-uk-v1"
SUPPORTED_MAPPING_VERSIONS = frozenset({"v1"})


@dataclass(frozen=True)
class AdapterError:
    code: str
    message: str
    source_row_number: int | None = None
    field: str = ""
    raw_value: str = ""
    recoverable: bool = True


@dataclass(frozen=True)
class FootballDataUKMatchDTO:
    source_row_number: int
    raw_row: dict[str, str]
    match_date: date
    home_team_name: str
    away_team_name: str
    home_goals: int
    away_goals: int
    optional_values: dict[str, str | None]


@dataclass(frozen=True)
class ParseResult:
    rows: list[FootballDataUKMatchDTO]
    errors: list[AdapterError]
    total_rows: int


REQUIRED_COLUMNS = frozenset({"Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG"})
OPTIONAL_PROVIDER_VALUE_COLUMNS = ("Avg>2.5", "Avg<2.5", "AvgC>2.5", "AvgC<2.5")
DATE_FORMATS = ("%d/%m/%Y", "%d/%m/%y", "%Y-%m-%d")


def parse_csv_file(path: Path, *, mapping_version: str = "v1") -> ParseResult:
    if mapping_version not in SUPPORTED_MAPPING_VERSIONS:
        return ParseResult(
            rows=[],
            errors=[
                AdapterError(
                    code=ImportErrorCode.SCHEMA_DRIFT,
                    message=f"Unsupported mapping version: {mapping_version}",
                    recoverable=False,
                )
            ],
            total_rows=0,
        )

    if not path.exists() or not path.is_file():
        return ParseResult(
            rows=[],
            errors=[
                AdapterError(
                    code=ImportErrorCode.INVALID_FILE,
                    message=f"CSV file does not exist: {path}",
                    recoverable=False,
                )
            ],
            total_rows=0,
        )

    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames is None:
                return ParseResult(
                    rows=[],
                    errors=[
                        AdapterError(
                            code=ImportErrorCode.INVALID_FILE,
                            message="CSV file has no header row.",
                            recoverable=False,
                        )
                    ],
                    total_rows=0,
                )

            headers = set(reader.fieldnames)
            missing = REQUIRED_COLUMNS - headers
            if missing:
                return ParseResult(
                    rows=[],
                    errors=[
                        AdapterError(
                            code=ImportErrorCode.MISSING_REQUIRED_COLUMN,
                            message=f"Missing required columns: {', '.join(sorted(missing))}",
                            recoverable=False,
                        )
                    ],
                    total_rows=0,
                )

            rows: list[FootballDataUKMatchDTO] = []
            errors: list[AdapterError] = []
            total_rows = 0
            for source_row_number, raw_row in enumerate(reader, start=2):
                total_rows += 1
                normalized_row = _normalize_raw_row(raw_row)
                dto, row_errors = _parse_row(normalized_row, source_row_number)
                errors.extend(row_errors)
                if dto is not None:
                    rows.append(dto)
            return ParseResult(rows=rows, errors=errors, total_rows=total_rows)
    except OSError as exc:
        return ParseResult(
            rows=[],
            errors=[
                AdapterError(
                    code=ImportErrorCode.INVALID_FILE,
                    message=str(exc),
                    recoverable=False,
                )
            ],
            total_rows=0,
        )


def _normalize_raw_row(raw_row: dict[str, Any]) -> dict[str, str]:
    return {str(key): "" if value is None else str(value).strip() for key, value in raw_row.items()}


def _parse_row(
    raw_row: dict[str, str],
    source_row_number: int,
) -> tuple[FootballDataUKMatchDTO | None, list[AdapterError]]:
    errors: list[AdapterError] = []
    match_date = _parse_date(raw_row["Date"])
    if match_date is None:
        errors.append(
            AdapterError(
                code=ImportErrorCode.INVALID_DATE,
                message="Invalid match date.",
                source_row_number=source_row_number,
                field="Date",
                raw_value=raw_row["Date"],
            )
        )

    home_goals = _parse_goals(raw_row["FTHG"])
    if home_goals is None:
        errors.append(
            AdapterError(
                code=ImportErrorCode.INVALID_SCORE,
                message="Invalid full-time home goals.",
                source_row_number=source_row_number,
                field="FTHG",
                raw_value=raw_row["FTHG"],
            )
        )

    away_goals = _parse_goals(raw_row["FTAG"])
    if away_goals is None:
        errors.append(
            AdapterError(
                code=ImportErrorCode.INVALID_SCORE,
                message="Invalid full-time away goals.",
                source_row_number=source_row_number,
                field="FTAG",
                raw_value=raw_row["FTAG"],
            )
        )

    optional_values: dict[str, str | None] = {}
    for column in OPTIONAL_PROVIDER_VALUE_COLUMNS:
        raw_value = raw_row.get(column, "")
        if raw_value == "":
            optional_values[column] = None
            continue
        odds_value = _parse_decimal(raw_value)
        if odds_value is None or odds_value <= Decimal("1"):
            errors.append(
                AdapterError(
                    code=ImportErrorCode.INVALID_ODDS,
                    message="Invalid optional provider odds-like value.",
                    source_row_number=source_row_number,
                    field=column,
                    raw_value=raw_value,
                )
            )
            continue
        optional_values[column] = str(odds_value)

    home_team_name = raw_row["HomeTeam"]
    away_team_name = raw_row["AwayTeam"]
    if not home_team_name:
        errors.append(
            AdapterError(
                code=ImportErrorCode.UNKNOWN_TEAM,
                message="Home team is blank.",
                source_row_number=source_row_number,
                field="HomeTeam",
            )
        )
    if not away_team_name:
        errors.append(
            AdapterError(
                code=ImportErrorCode.UNKNOWN_TEAM,
                message="Away team is blank.",
                source_row_number=source_row_number,
                field="AwayTeam",
            )
        )

    if errors:
        return None, errors
    if match_date is None or home_goals is None or away_goals is None:
        return None, errors

    return (
        FootballDataUKMatchDTO(
            source_row_number=source_row_number,
            raw_row=raw_row,
            match_date=match_date,
            home_team_name=home_team_name,
            away_team_name=away_team_name,
            home_goals=home_goals,
            away_goals=away_goals,
            optional_values=optional_values,
        ),
        errors,
    )


def _parse_date(value: str) -> date | None:
    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(value, date_format).date()
        except ValueError:
            continue
    return None


def _parse_goals(value: str) -> int | None:
    try:
        goals = int(value)
    except ValueError:
        return None
    if goals < 0:
        return None
    return goals


def _parse_decimal(value: str) -> Decimal | None:
    try:
        return Decimal(value)
    except InvalidOperation:
        return None
