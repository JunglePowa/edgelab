# EdgeLab

EdgeLab is a Django modular monolith for quantitative research of football markets.

Current implementation phase: Phase 01 — Core Football Domain.

## Local Setup

```bash
py -3.14 -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\pip install -r requirements-dev.lock
.\.venv\Scripts\pip install --no-deps -e .
Copy-Item .env.example .env
```

## Checks

```bash
.\.venv\Scripts\ruff check .
.\.venv\Scripts\ruff format --check .
.\.venv\Scripts\mypy .
.\.venv\Scripts\pytest
.\.venv\Scripts\python manage.py check
.\.venv\Scripts\python manage.py makemigrations --check --dry-run
```

## Docker

```bash
Copy-Item .env.example .env
docker compose up --build
docker compose exec web python manage.py migrate
```

Health endpoints:

- `GET /health/live`
- `GET /health/ready`

Implemented phases:

- Phase 00 — Foundation
- Phase 01 — Core Football Domain

Phase 01 does not include raw payloads, import batches, football-data importers, odds, features, ML, prediction, strategy, risk, backtesting, paper trading, dashboard, or Telegram.
