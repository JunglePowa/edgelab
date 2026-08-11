# Testing Strategy

## Unit

Тестируют:

- pure domain logic;
- probability math;
- value;
- risk;
- staking;
- settlement;
- metrics;
- DSL operators.

## Integration

Тестируют:

- repositories;
- transactions;
- migrations;
- provider imports;
- Celery tasks;
- object storage.

## Functional

Тестируют:

- API;
- admin actions;
- end-to-end use cases;
- paper trading flows.

## Regression

Фиксированные datasets и ожидаемые результаты.

## Property-based

Полезно для:

- bankroll invariants;
- probabilities;
- DSL evaluation;
- idempotency;
- settlement.
