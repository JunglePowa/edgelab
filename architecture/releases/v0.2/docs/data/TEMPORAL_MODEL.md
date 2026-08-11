# Temporal Model

## Временные оси

- Event time: когда событие произошло.
- Observed time: когда значение относилось к источнику.
- Received time: когда EdgeLab получил данные.
- Recorded time: когда запись сохранена.
- Decision time: момент принятия решения.
- Validity time: период действия нормализованной записи.

## Базовое правило

```text
observed_at <= decision_time < kickoff_at
```

## Match

Хранить scheduled_kickoff_at, current_kickoff_at, kickoff_version и status_observed_at. Переносы не затирают историю.

## OddsSnapshot

Обязательны observed_at, received_at и recorded_at. Closing odds выбираются policy, а не хранятся как магическое поле.

## Statistics

Финальная статистика становится доступной только после завершения матча. Rolling features используют только матчи, завершённые до decision time.

## TeamRatingSnapshot

Используется последний рейтинг, реально доступный до decision time.

## Feature Snapshot

Ключ: match + decision_time + feature_set_version + build_version. Snapshot immutable.

## Prediction

Связан с match, decision_time, feature snapshot и model version.

## Backtest

Хранит decision-time policy: fixed offset, latest before cutoff, daily batch или provider-specific rule.

## Bitemporal readiness

MVP не требует полноценной bitemporal БД, но различает valid time и system time. Исправление создаёт новую версию и audit event.
