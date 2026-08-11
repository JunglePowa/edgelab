# Phase 00 — Foundation

## Goal

Создать production-ready каркас без футбольного домена.

## Deliverables

- Python project and lock;
- Django project;
- split settings: base/local/test/production;
- PostgreSQL;
- Redis;
- Celery and beat wiring;
- Docker Compose;
- pytest and pytest-django;
- Ruff;
- mypy and django-stubs;
- pre-commit;
- structured JSON logging;
- correlation id;
- `/health/live`;
- `/health/ready`;
- CI pipeline;
- `.env.example`;
- README commands;
- initial implementation ADR index.

## Do not implement

- football models;
- providers;
- odds;
- feature engine;
- ML;
- strategies;
- backtesting;
- Telegram.

## Acceptance Criteria

- containers start;
- migrations run;
- health endpoints work;
- Celery connects;
- tests pass;
- lint/type checks pass;
- no pending migrations.

## Stop

After report, do not start Phase 01.
