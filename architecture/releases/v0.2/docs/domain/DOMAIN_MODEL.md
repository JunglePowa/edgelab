# Domain Model

## Карта системы

```text
Data Platform → Research Platform → Decision Platform → Delivery Platform
```

## Bounded Contexts

### Competition Context
Страны, соревнования, сезоны, туры.

### Team Context
Команды, алиасы, стадионы, география и идентичность команды во времени.

### Match Context
Матчи, участники, kickoff, статус, результат, переносы и отмены.

### Odds Context
Рынки, исходы, букмекеры, агрегаторы, odds snapshots и closing policy.

### Statistics Context
Матчевая статистика, статистика команды и ratings snapshots.

### Provider Context
Провайдеры, raw payloads, import batches, mappings и ошибки.

### Feature Context
Feature definitions, versions, sets и match feature snapshots.

### Experiment Context
Гипотезы, dataset versions, runs, результаты и выводы.

### Prediction Context
Model versions, inference, probabilities и explanations.

### Strategy Context
Версионируемые правила, evaluations и signal candidates.

### Backtest Context
Хронологическое выполнение, ставки, settlement, metrics и equity curve.

### Risk Context
Staking plans, limits, exposure и stop criteria.

### Paper Trading Context
Virtual bets, bankroll ledger и settlement.

### Signal Context
Финальное решение после Strategy и Risk.

### Notification Context
Доставка сигналов, результатов и operational alerts.

## Зависимости

```text
Competition + Team + Provider → Match
Match + Odds + Statistics → Features
Features → Prediction → Strategy → Risk → Signal
Signal → Paper Trading → Notification
```

## Правила

- Контекст пишет только в собственные сущности.
- Delivery не содержит бизнес-логику.
- Provider не диктует внутреннюю модель.
- Research не изменяет исторические факты.
- Decision использует опубликованные feature snapshots.
