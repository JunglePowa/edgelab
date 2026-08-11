# Change Classification

## Small

- локальное исправление;
- без миграций;
- без API contract changes.

## Medium

- новый service/use case;
- новые модели без разрушительных изменений;
- новые endpoints;
- новые Celery tasks.

## Large

- новый bounded context;
- изменение temporal model;
- смена ownership;
- новая модель расчёта;
- migration с backfill;
- изменение public contracts.

Для Large change обязателен ADR или design document.
