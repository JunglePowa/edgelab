# ADR-003: Temporal Integrity

Status: Accepted

## Context

Большинство ошибок футбольных бэктестов связано с использованием будущих данных, закрывающей линии или неправильно рассчитанной формы.

## Decision

Все изменяемые данные должны иметь время наблюдения. Любой прогноз и backtest выполняются относительно decision time.

## Rule

```text
observed_at <= decision_time < kickoff_at
```

## Requirements

- odds snapshots хранят observed_at;
- statistics snapshots хранят observed_at;
- feature snapshots содержат as_of;
- backtest фиксирует decision-time policy;
- тесты намеренно добавляют будущие данные и проверяют их исключение.

## Consequences

Схема данных и вычисления становятся сложнее, но результаты остаются реалистичными и воспроизводимыми.
