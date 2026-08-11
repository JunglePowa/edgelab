# ORM Rules

## Производительность

- `select_related`;
- `prefetch_related`;
- `only/defer` при больших моделях;
- pagination;
- bulk operations;
- avoid N+1.

## Транзакции

`transaction.atomic` для составных операций.

`select_for_update` для:

- ledger;
- settlement;
- idempotent state transitions;
- critical counters.

## Constraints

Полагаться на:

- UniqueConstraint;
- CheckConstraint;
- indexes.

Не заменять DB constraints только Python-проверками.
