# Phase Report: Phase 02 — Historical Import

## Scope

Implemented Football-Data.co.uk historical CSV import only.

Explicitly not implemented:

- Phase 03 odds domain;
- bookmaker, market, selection, odds snapshot models;
- odds normalization;
- providers beyond Football-Data.co.uk;
- feature engineering, ML, prediction, strategy, risk, backtesting, paper trading, Telegram.

## Architecture

- `RawPayload` is immutable and deduplicated by `provider + checksum`.
- `ImportBatch` records parser/mapping/mode/configuration idempotency and counters.
- `ImportItem` records row-level state, parsed provider values, and resolved match references.
- `ImportError` records structured taxonomy, including `RESULT_CONFLICT`.
- `FootballDataUK` adapter returns DTOs and has no Django model writes.
- Import workflow is in service layer and reuses Phase 01 match/result services.

## Database Impact

Added providers migration `0002` with:

- `RawPayload`;
- `ImportBatch`;
- `ImportItem`;
- `ImportError`;
- CHECK constraints for import enums and raw payload size;
- unique constraints for raw checksum, batch idempotency, and batch row numbers;
- indexes for batch status/provider, item status/match/row, error code, raw checksum.

## Security Impact

- No secrets added.
- Raw payload storage defaults to local `var/raw_payloads`.
- `var/` is ignored by Git.
- Command reads local CSV paths only and does not perform network access.

## Testing Impact

Added regression coverage for:

- missing required CSV columns;
- DTO parsing and optional provider values;
- unresolved team quarantine;
- upsert match/result creation;
- import idempotency;
- result conflict quarantine;
- validate mode with no domain writes;
- management command wrapper.

## Verification

Local checks passed:

- `python manage.py check`;
- `python manage.py makemigrations --check --dry-run`;
- `pytest`;
- `ruff check .`;
- `ruff format --check .`;
- `mypy .`.

Docker/PostgreSQL verification must be run against an available Docker daemon.

## Remaining Risks

- `ProviderEntityMapping` remains a polymorphic mapping with service-level internal entity
  validation, not database-level foreign-key integrity.
- Football-Data date-only rows use 12:00 UTC as deterministic canonical kickoff until a richer
  kickoff source is introduced.
