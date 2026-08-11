# Data Ownership

| Context | Владеет |
|---|---|
| Competition | Country, Competition, Season, Round |
| Team | Team, Alias, Venue |
| Match | Match, Participant, Result, Status |
| Odds | Market, Selection, OddsSnapshot |
| Statistics | StatisticsSnapshot, RatingSnapshot |
| Provider | Provider, RawPayload, ImportBatch, Mapping |
| Feature | FeatureDefinition, FeatureSnapshot |
| Experiment | Experiment, DatasetVersion, Run |
| Prediction | ModelVersion, Prediction |
| Strategy | StrategyVersion, Evaluation |
| Risk | RiskPolicy, ExposureSnapshot |
| Signal | Signal |
| Backtest | BacktestRun, BacktestBet, Metrics |
| Paper Trading | VirtualBet, Settlement |
| Bankroll | Account, LedgerTransaction |
| Notification | Notification, DeliveryAttempt |

Правила:
- контекст не пишет в таблицы другого контекста;
- изменения идут через service contract;
- cross-context foreign keys допустимы, ownership остаётся логическим;
- удаление владельца учитывает downstream immutable records.
