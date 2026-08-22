# Historical Import

Phase 02 implements the Football-Data.co.uk historical CSV import boundary.

## Scope

- Source: Football-Data.co.uk CSV files only.
- Domain write path: Phase 01 services for `Match` and `MatchResult`.
- Supported command:

```bash
python manage.py import_football_data <file> --competition EPL --season 2026/27 --mode upsert
```

Supported command modes are `validate`, `dry-run`, and `upsert`. The model enum also reserves
`REPROCESS_RAW` for later controlled reprocessing.

## Architecture

`providers.adapters.football_data_uk` parses CSV rows into frozen DTOs. The adapter does not import
Django models and does not write domain state.

`providers.importers` owns the application workflow:

- create or reuse immutable `RawPayload` by `provider + checksum`;
- create or reuse `ImportBatch` by raw payload, parser version, mapping version, mode, and
  configuration hash;
- process each row in its own transaction;
- quarantine row-level errors without rolling back the full batch;
- call Phase 01 services to create matches and final results.

Optional Football-Data columns such as `Avg>2.5` are persisted only in `ImportItem.parsed_values` as
provider values. Phase 02 does not create bookmaker, market, selection, odds snapshot, or normalized
odds models.

## Team Resolution

Resolution order:

1. active `ProviderEntityMapping` for `provider + TEAM + external_id`;
2. provider-scoped `TeamAlias.normalized_alias`;
3. any exact `TeamAlias.normalized_alias`;
4. unresolved quarantine with `UNKNOWN_TEAM` or `AMBIGUOUS_TEAM`.

## Match Identity

Imported match identity is canonical:

- competition;
- season;
- home team;
- away team;
- scheduled kickoff at 12:00 UTC for the CSV match date.

Provider match IDs are not used as canonical identity.

## Result Conflicts

If a canonical match already has the same score, the row is skipped idempotently. If the score
differs, the row is quarantined with `RESULT_CONFLICT`; no second `MatchResult` is created.

## Local Storage

Raw files are copied under `RAW_PAYLOAD_STORAGE_DIR`, defaulting to `var/raw_payloads`. `var/` is
excluded from Git.
