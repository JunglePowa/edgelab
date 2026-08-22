from __future__ import annotations

import hashlib
import json
import shutil
from dataclasses import dataclass
from datetime import UTC, datetime, time
from pathlib import Path
from typing import Any

from competitions.models import Competition, Season
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone
from matches.models import Match
from matches.services import create_match, set_match_result
from teams.models import Team, TeamAlias
from teams.services import normalize_alias

from providers.adapters.football_data_uk import (
    PARSER_VERSION,
    AdapterError,
    FootballDataUKMatchDTO,
    parse_csv_file,
)
from providers.models import (
    DataProvider,
    EntityType,
    ImportBatch,
    ImportBatchStatus,
    ImportError,
    ImportErrorCode,
    ImportItem,
    ImportItemStatus,
    ImportMode,
    ProviderEntityMapping,
    ProviderStatus,
    ProviderType,
    RawPayload,
)


@dataclass(frozen=True)
class ImportRequest:
    file_path: Path
    provider_code: str
    competition_code: str
    season_label: str
    mode: str
    mapping_version: str = "v1"


@dataclass(frozen=True)
class TeamResolution:
    team: Team | None
    method: str
    error_code: str | None = None
    message: str = ""


def import_football_data_file(request: ImportRequest) -> ImportBatch:
    mode = _normalize_mode(request.mode)
    provider = _get_or_create_football_data_provider(request.provider_code)
    raw_payload = _get_or_create_raw_payload(
        provider=provider,
        path=request.file_path,
        mapping_version=request.mapping_version,
    )
    configuration_hash = _configuration_hash(request=request, mode=mode)
    batch, created = ImportBatch.objects.get_or_create(
        raw_payload=raw_payload,
        parser_version=PARSER_VERSION,
        mapping_version=request.mapping_version,
        import_mode=mode,
        configuration_hash=configuration_hash,
        defaults={
            "provider": provider,
            "status": ImportBatchStatus.PENDING,
        },
    )
    if not created and batch.is_finished:
        return batch
    if not created:
        batch.items.all().delete()
        batch.errors.all().delete()

    batch.status = ImportBatchStatus.RUNNING
    batch.started_at = timezone.now()
    batch.finished_at = None
    batch.save(update_fields=["status", "started_at", "finished_at"])

    competition = Competition.objects.filter(code=request.competition_code).first()
    season = (
        Season.objects.select_related("competition")
        .filter(competition__code=request.competition_code, label=request.season_label)
        .first()
    )
    if competition is None or season is None:
        _fail_batch(
            batch=batch,
            code=ImportErrorCode.UNSUPPORTED_COMPETITION,
            message="Competition or season does not exist.",
            details={
                "competition": request.competition_code,
                "season": request.season_label,
            },
        )
        return batch

    parse_result = parse_csv_file(request.file_path, mapping_version=request.mapping_version)
    _store_parse_errors(batch, parse_result.errors)
    if _has_systemic_parse_error(parse_result.errors):
        _finish_batch(
            batch=batch, status=ImportBatchStatus.FAILED, total_rows=parse_result.total_rows
        )
        return batch

    batch.total_rows = parse_result.total_rows
    batch.parsed_rows = len(parse_result.rows)
    batch.save(update_fields=["total_rows", "parsed_rows"])

    for dto in parse_result.rows:
        _process_row(
            batch=batch,
            provider=provider,
            competition=competition,
            season=season,
            dto=dto,
            mode=mode,
        )

    _refresh_batch_counters(batch)
    return batch


def _normalize_mode(value: str) -> str:
    normalized = value.strip().upper().replace("-", "_")
    aliases = {
        "VALIDATE": ImportMode.VALIDATE_ONLY,
        "VALIDATE_ONLY": ImportMode.VALIDATE_ONLY,
        "DRY_RUN": ImportMode.DRY_RUN,
        "UPSERT": ImportMode.UPSERT,
        "REPROCESS_RAW": ImportMode.REPROCESS_RAW,
    }
    try:
        return str(aliases[normalized])
    except KeyError as exc:
        msg = f"Unsupported import mode: {value}"
        raise ValidationError(msg) from exc


def _get_or_create_football_data_provider(code: str) -> DataProvider:
    provider, _created = DataProvider.objects.get_or_create(
        code=code.upper(),
        defaults={
            "name": "Football-Data.co.uk",
            "provider_type": ProviderType.HISTORICAL_RESULTS,
            "status": ProviderStatus.ACTIVE,
            "attribution_text": "Football-Data.co.uk",
        },
    )
    return provider


def _get_or_create_raw_payload(
    *,
    provider: DataProvider,
    path: Path,
    mapping_version: str,
) -> RawPayload:
    if not path.exists() or not path.is_file():
        raise ValidationError(f"CSV file does not exist: {path}")
    checksum = _sha256_file(path)
    existing = RawPayload.objects.filter(provider=provider, checksum=checksum).first()
    if existing is not None:
        return existing

    storage_dir = Path(settings.RAW_PAYLOAD_STORAGE_DIR) / provider.code
    storage_dir.mkdir(parents=True, exist_ok=True)
    target_path = storage_dir / f"{checksum}{path.suffix.lower() or '.csv'}"
    if not target_path.exists():
        shutil.copyfile(path, target_path)

    payload = RawPayload(
        provider=provider,
        source_reference=str(path),
        storage_uri=str(target_path),
        original_filename=path.name,
        content_type="text/csv",
        checksum=checksum,
        received_at=timezone.now(),
        size_bytes=path.stat().st_size,
        parser_version=PARSER_VERSION,
        metadata={"mapping_version": mapping_version},
    )
    payload.full_clean()
    payload.save()
    return payload


def _process_row(
    *,
    batch: ImportBatch,
    provider: DataProvider,
    competition: Competition,
    season: Season,
    dto: FootballDataUKMatchDTO,
    mode: str,
) -> None:
    with transaction.atomic():
        item = ImportItem.objects.create(
            batch=batch,
            source_row_number=dto.source_row_number,
            raw_row=dto.raw_row,
            raw_row_hash=_hash_json(dto.raw_row),
            parsed_values=_parsed_values(dto),
        )
        home_resolution = _resolve_team(provider=provider, raw_name=dto.home_team_name)
        away_resolution = _resolve_team(provider=provider, raw_name=dto.away_team_name)
        item.resolution_metadata = {
            "home": {"raw": dto.home_team_name, "method": home_resolution.method},
            "away": {"raw": dto.away_team_name, "method": away_resolution.method},
        }
        if home_resolution.team is None:
            _quarantine_item(
                item=item,
                code=home_resolution.error_code or ImportErrorCode.UNKNOWN_TEAM,
                message=home_resolution.message,
                field="HomeTeam",
                raw_value=dto.home_team_name,
            )
            return
        if away_resolution.team is None:
            _quarantine_item(
                item=item,
                code=away_resolution.error_code or ImportErrorCode.UNKNOWN_TEAM,
                message=away_resolution.message,
                field="AwayTeam",
                raw_value=dto.away_team_name,
            )
            return
        if home_resolution.team.id == away_resolution.team.id:
            _quarantine_item(
                item=item,
                code=ImportErrorCode.MAPPING_CONFLICT,
                message="Home and away resolved to the same team.",
            )
            return

        kickoff_at = datetime.combine(dto.match_date, time(hour=12), tzinfo=UTC)
        matches = list(
            Match.objects.filter(
                competition=competition,
                season=season,
                home_team=home_resolution.team,
                away_team=away_resolution.team,
                scheduled_kickoff_at=kickoff_at,
            )
        )
        if len(matches) > 1:
            _quarantine_item(
                item=item,
                code=ImportErrorCode.DUPLICATE_MATCH,
                message="Multiple canonical matches found for row identity.",
            )
            return

        if mode in {ImportMode.VALIDATE_ONLY, ImportMode.DRY_RUN}:
            item.status = ImportItemStatus.SKIPPED
            item.resolution_metadata |= {"validated": True, "dry_run": mode == ImportMode.DRY_RUN}
            item.save(update_fields=["status", "resolution_metadata"])
            return

        match = (
            matches[0]
            if matches
            else _create_match(
                competition=competition,
                season=season,
                home_team=home_resolution.team,
                away_team=away_resolution.team,
                kickoff_at=kickoff_at,
            )
        )
        item.resolved_match = match

        existing_result = getattr(match, "result", None)
        if existing_result is not None:
            if (
                existing_result.home_goals == dto.home_goals
                and existing_result.away_goals == dto.away_goals
            ):
                item.status = ImportItemStatus.SKIPPED
                item.save(update_fields=["status", "resolved_match", "resolution_metadata"])
                return
            _quarantine_item(
                item=item,
                code=ImportErrorCode.RESULT_CONFLICT,
                message="Canonical match already has a different final score.",
                details={
                    "existing": {
                        "home_goals": existing_result.home_goals,
                        "away_goals": existing_result.away_goals,
                    },
                    "incoming": {"home_goals": dto.home_goals, "away_goals": dto.away_goals},
                },
            )
            return

        set_match_result(
            match=match,
            home_goals=dto.home_goals,
            away_goals=dto.away_goals,
            confirmed_at=timezone.now(),
        )
        item.status = ImportItemStatus.IMPORTED if not matches else ImportItemStatus.UPDATED
        item.save(update_fields=["status", "resolved_match", "resolution_metadata"])


def _create_match(
    *,
    competition: Competition,
    season: Season,
    home_team: Team,
    away_team: Team,
    kickoff_at: datetime,
) -> Match:
    return create_match(
        competition=competition,
        season=season,
        home_team=home_team,
        away_team=away_team,
        kickoff_at=kickoff_at,
    )


def _resolve_team(*, provider: DataProvider, raw_name: str) -> TeamResolution:
    mapping = (
        ProviderEntityMapping.objects.filter(
            provider=provider,
            entity_type=EntityType.TEAM,
            external_id=raw_name,
            valid_to__isnull=True,
        )
        .order_by("-valid_from")
        .first()
    )
    if mapping is not None:
        team = Team.objects.filter(id=mapping.internal_entity_id).first()
        if team is None:
            return TeamResolution(
                team=None,
                method="provider_mapping",
                error_code=ImportErrorCode.MAPPING_CONFLICT,
                message="Provider mapping points to a missing team.",
            )
        return TeamResolution(team=team, method="provider_mapping")

    normalized = normalize_alias(raw_name)
    provider_aliases = _distinct_alias_teams(
        TeamAlias.objects.filter(provider=provider, normalized_alias=normalized)
    )
    if len(provider_aliases) == 1:
        return TeamResolution(team=provider_aliases[0], method="provider_alias")
    if len(provider_aliases) > 1:
        return TeamResolution(
            team=None,
            method="provider_alias",
            error_code=ImportErrorCode.AMBIGUOUS_TEAM,
            message="Provider alias resolves to multiple teams.",
        )

    aliases = _distinct_alias_teams(TeamAlias.objects.filter(normalized_alias=normalized))
    if len(aliases) == 1:
        return TeamResolution(team=aliases[0], method="normalized_alias")
    if len(aliases) > 1:
        return TeamResolution(
            team=None,
            method="normalized_alias",
            error_code=ImportErrorCode.AMBIGUOUS_TEAM,
            message="Normalized alias resolves to multiple teams.",
        )
    return TeamResolution(
        team=None,
        method="unresolved",
        error_code=ImportErrorCode.UNKNOWN_TEAM,
        message="Team could not be resolved.",
    )


def _distinct_alias_teams(queryset: Any) -> list[Team]:
    teams_by_id: dict[Any, Team] = {}
    for alias in queryset.select_related("team"):
        teams_by_id[alias.team_id] = alias.team
    return list(teams_by_id.values())


def _store_parse_errors(batch: ImportBatch, errors: list[AdapterError]) -> None:
    for error in errors:
        item = None
        if error.source_row_number is not None:
            item, _created = ImportItem.objects.get_or_create(
                batch=batch,
                source_row_number=error.source_row_number,
                defaults={
                    "raw_row": {},
                    "raw_row_hash": _hash_json({"row": error.source_row_number}),
                    "status": ImportItemStatus.QUARANTINED,
                },
            )
        ImportError.objects.create(
            batch=batch,
            item=item,
            code=error.code,
            message=error.message,
            field=error.field,
            raw_value=error.raw_value,
            recoverable=error.recoverable,
        )


def _has_systemic_parse_error(errors: list[AdapterError]) -> bool:
    return any(not error.recoverable and error.source_row_number is None for error in errors)


def _quarantine_item(
    *,
    item: ImportItem,
    code: str,
    message: str,
    field: str = "",
    raw_value: str = "",
    details: dict[str, Any] | None = None,
) -> None:
    item.status = ImportItemStatus.QUARANTINED
    item.error_reference = str(code)
    item.save(update_fields=["status", "error_reference", "resolution_metadata", "resolved_match"])
    ImportError.objects.create(
        batch=item.batch,
        item=item,
        code=code,
        message=message,
        field=field,
        raw_value=raw_value,
        recoverable=True,
        details=details or {},
    )


def _fail_batch(
    *,
    batch: ImportBatch,
    code: str,
    message: str,
    details: dict[str, Any] | None = None,
) -> None:
    ImportError.objects.create(
        batch=batch,
        code=code,
        message=message,
        recoverable=False,
        details=details or {},
    )
    _finish_batch(batch=batch, status=ImportBatchStatus.FAILED, total_rows=batch.total_rows)


def _finish_batch(*, batch: ImportBatch, status: str, total_rows: int) -> None:
    batch.status = status
    batch.total_rows = total_rows
    batch.finished_at = timezone.now()
    batch.error_summary = _error_summary(batch)
    batch.report = _report(batch)
    batch.summary = _summary(batch)
    batch.save(
        update_fields=[
            "status",
            "total_rows",
            "finished_at",
            "error_summary",
            "report",
            "summary",
        ]
    )


def _refresh_batch_counters(batch: ImportBatch) -> None:
    items = batch.items.all()
    batch.imported_count = items.filter(status=ImportItemStatus.IMPORTED).count()
    batch.updated_count = items.filter(status=ImportItemStatus.UPDATED).count()
    batch.skipped_count = items.filter(status=ImportItemStatus.SKIPPED).count()
    batch.quarantined_count = items.filter(status=ImportItemStatus.QUARANTINED).count()
    batch.failed_count = items.filter(status=ImportItemStatus.FAILED).count()
    batch.unknown_teams_count = batch.errors.filter(code=ImportErrorCode.UNKNOWN_TEAM).count()
    batch.duplicate_candidates_count = batch.errors.filter(
        code=ImportErrorCode.DUPLICATE_MATCH
    ).count()
    if batch.failed_count:
        status = ImportBatchStatus.PARTIAL
    elif batch.quarantined_count:
        status = (
            ImportBatchStatus.PARTIAL
            if batch.imported_count or batch.updated_count or batch.skipped_count
            else ImportBatchStatus.QUARANTINED
        )
    else:
        status = ImportBatchStatus.SUCCESS
    batch.status = status
    batch.finished_at = timezone.now()
    batch.error_summary = _error_summary(batch)
    batch.report = _report(batch)
    batch.summary = _summary(batch)
    batch.save(
        update_fields=[
            "imported_count",
            "updated_count",
            "skipped_count",
            "quarantined_count",
            "failed_count",
            "unknown_teams_count",
            "duplicate_candidates_count",
            "status",
            "finished_at",
            "error_summary",
            "report",
            "summary",
        ]
    )


def _error_summary(batch: ImportBatch) -> dict[str, int]:
    summary: dict[str, int] = {}
    for error in batch.errors.all():
        summary[error.code] = summary.get(error.code, 0) + 1
    return summary


def _report(batch: ImportBatch) -> dict[str, Any]:
    return {
        "status": batch.status,
        "total_rows": batch.total_rows,
        "parsed_rows": batch.parsed_rows,
        "imported": batch.imported_count,
        "updated": batch.updated_count,
        "skipped": batch.skipped_count,
        "quarantined": batch.quarantined_count,
        "failed": batch.failed_count,
        "errors": batch.error_summary,
    }


def _summary(batch: ImportBatch) -> str:
    return (
        f"{batch.status}: total={batch.total_rows}, parsed={batch.parsed_rows}, "
        f"imported={batch.imported_count}, updated={batch.updated_count}, "
        f"skipped={batch.skipped_count}, quarantined={batch.quarantined_count}, "
        f"failed={batch.failed_count}"
    )


def _parsed_values(dto: FootballDataUKMatchDTO) -> dict[str, Any]:
    return {
        "match_date": dto.match_date.isoformat(),
        "home_team": dto.home_team_name,
        "away_team": dto.away_team_name,
        "home_goals": dto.home_goals,
        "away_goals": dto.away_goals,
        "provider_optional_values": dto.optional_values,
    }


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _hash_json(value: dict[str, Any]) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(payload.encode()).hexdigest()


def _configuration_hash(*, request: ImportRequest, mode: str) -> str:
    return _hash_json(
        {
            "provider": request.provider_code.upper(),
            "competition": request.competition_code,
            "season": request.season_label,
            "mode": mode,
            "mapping_version": request.mapping_version,
        }
    )
