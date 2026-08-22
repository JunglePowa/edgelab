# Phase Report

## Phase

Phase 00 — Foundation.

## Goal

Create a production-ready Django foundation without football domain implementation.

## Documents Read

- `START_HERE.md`
- `AGENTS.md`
- `MASTER_PROMPT.md`
- `PROCESSING_RULES.md`
- `CURRENT_STATUS.md`
- `IMPLEMENTATION_ROADMAP.md`
- `architecture/ARCHITECTURE_INDEX.md`
- `codex/prompts/phases/PHASE_00_FOUNDATION.md`
- DevOps v0.9 docs and ADR-046
- v1.0 starter-kit docs
- v1.1 engineering, Python, Django, database, testing, security, performance, and documentation docs

## Architecture Decisions

- Django project uses split settings: base, local, test, production.
- PostgreSQL is the default runtime database.
- Redis is wired for cache, Celery broker, and Celery result backend.
- Health endpoints expose liveness and readiness only.
- Logs are structured JSON and include a correlation id.
- Docker Compose defines web, worker, beat, PostgreSQL, and Redis services.

## Files Changed

- `.github/workflows/ci.yml`
- `.dockerignore`
- `.env.example`
- `.gitignore`
- `.pre-commit-config.yaml`
- `Dockerfile`
- `README.md`
- `backend/edgelab/`
- `backend/health/`
- `docker-compose.yml`
- `docs/adr/README.md`
- `docs/reports/phase-00-foundation.md`
- `manage.py`
- `pyproject.toml`
- `requirements-dev.lock`
- `requirements.lock`
- `tests/`

## Database / Migrations

Only built-in Django app migrations are expected. No EdgeLab domain models were added.

## Tests

Health endpoint and settings smoke tests were added.

## Commands and Results

- `py -3.14 -m venv .venv` — virtual environment created.
- `.\.venv\Scripts\python -m pip install --upgrade pip` — pip upgraded.
- `.\.venv\Scripts\pip install -e ".[dev]"` — first resolver attempt failed because `celery[redis]` requires `redis<6`; dependency range was corrected.
- `.\.venv\Scripts\pip install -e ".[dev]"` — timed out after packages were installed; stale pip/python installer processes were stopped.
- `.\.venv\Scripts\pip freeze --exclude-editable` — generated lock files.
- `.\.venv\Scripts\ruff check .` — passed after formatting/type cleanup.
- `.\.venv\Scripts\ruff format --check .` — passed.
- `.\.venv\Scripts\mypy .` — passed.
- `.\.venv\Scripts\pytest` — 3 passed.
- `$env:DJANGO_SETTINGS_MODULE='edgelab.settings.test'; .\.venv\Scripts\python manage.py check` — passed.
- `$env:DJANGO_SETTINGS_MODULE='edgelab.settings.test'; .\.venv\Scripts\python manage.py makemigrations --check --dry-run` — no changes detected.
- `$env:DJANGO_SETTINGS_MODULE='edgelab.settings.test'; .\.venv\Scripts\python manage.py migrate --noinput` — built-in Django migrations applied successfully on test DB.
- `$env:PYTHONIOENCODING='utf-8'; .\.venv\Scripts\python -m celery -A edgelab report` — Celery app loaded with Redis transport/result settings.
- `$env:DJANGO_SETTINGS_MODULE='edgelab.settings.production'; ...; .\.venv\Scripts\python manage.py check --deploy` — passed with long smoke secret and HSTS enabled.
- `docker --version; docker compose version; docker compose config` — failed because Docker CLI is not installed on this machine.

## Security and Performance

Secrets are read from environment variables. Production settings require explicit secret and allowed hosts. No external paid services or bookmaker integrations were added.

## Known Limitations

Docker runtime was defined but could not be started locally because Docker CLI is not installed on this machine.

## Next Recommended Phase

Phase 01 — Core Football Domain, only after explicit approval.
