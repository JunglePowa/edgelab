# Phase Report

## Phase

Phase 01 — Core Football Domain.

## Goal

Implement the base football domain and provider mappings without historical import, odds, features, ML, risk, backtesting, paper trading, dashboard, or Telegram.

## Documents read

- `START_HERE.md`
- `AGENTS.md`
- `MASTER_PROMPT.md`
- `PROCESSING_RULES.md`
- `CURRENT_STATUS.md`
- `IMPLEMENTATION_ROADMAP.md`
- `architecture/ARCHITECTURE_INDEX.md`
- `codex/prompts/phases/PHASE_01_CORE_DOMAIN.md`
- Domain and data documents from `architecture/releases/v0.2/`
- Physical data model documents from `architecture/releases/v0.3/`
- Django, ORM, testing, migration, and data integrity rules from v1.1

## ADR reviewed

- ADR-007 logical context boundaries
- ADR-008 immutable snapshots
- ADR-009 ledger bankroll
- ADR-010 feature registry
- ADR-011 no full event sourcing
- ADR-012 UUID and bigint identity
- ADR-013 hybrid feature storage
- ADR-014 closing odds policy
- ADR-015 TextChoices plus CHECK constraints
- ADR-016 measure before partitioning
- ADR-017 no hard delete for research lineage

## Bounded contexts

- Competition
- Team
- Match
- Provider

## Entities implemented

- `Country`
- `Competition`
- `Season`
- `Team`
- `TeamAlias`
- `Match`
- `MatchParticipant`
- `MatchResult`
- `MatchStatusHistory`
- `DataProvider`
- `ProviderEntityMapping`

## Constraints

- Unique country, competition, season, aliases, provider codes, and active provider mappings.
- Check constraints for season dates, enum values, team identity, result score bounds, confidence bounds, and validity windows.
- One-to-one result per match.

## Indexes

- Season lookup by competition/start date.
- Team lookup by name and country/name.
- Match lookup by season/kickoff, home/kickoff, away/kickoff, and status/kickoff.
- Provider mapping lookup by external and internal identity.
- Status history lookup by match/observed time and provider/observed time.

## Files changed

See final Codex response and git diff/stat.

## Migrations

Schema-only initial migrations were created for `competitions`, `teams`, `providers`, and `matches`.

## Tests added

DB constraints, services, selectors-ready data shape, admin registration, match invariants, status history, team alias identity boundaries, score bounds, and provider mapping behavior.

## Commands run

- `$env:DJANGO_SETTINGS_MODULE='edgelab.settings.test'; .\.venv\Scripts\python manage.py check`
- `$env:DJANGO_SETTINGS_MODULE='edgelab.settings.test'; .\.venv\Scripts\python manage.py makemigrations --check --dry-run`
- `$env:DJANGO_SETTINGS_MODULE='edgelab.settings.test'; .\.venv\Scripts\python manage.py migrate --noinput`
- `.\.venv\Scripts\pytest`
- `.\.venv\Scripts\ruff check .`
- `.\.venv\Scripts\ruff format --check .`
- `.\.venv\Scripts\mypy .`

## Results

- Django system check: no issues.
- Migration check: no changes detected.
- Migration apply smoke: all built-in and Phase 01 migrations applied successfully.
- Pytest: 31 passed.
- Ruff lint: all checks passed.
- Ruff format: 63 files already formatted.
- Mypy: no issues found in 63 source files.

## Known limitations

- Complex match reconciliation is intentionally deferred to Phase 02.
- Raw payloads and import batches are intentionally not implemented.
- Docker was not used for Phase 01 verification in this local environment.

## Next recommended task

Architecture gate for Phase 01, then Phase 02 only after explicit approval.
