# Django Model Mapping Blueprint

## Apps

- `competitions`: Country, Competition, Season;
- `teams`: Team, TeamAlias, Venue;
- `matches`: Match, MatchResult, MatchScheduleVersion;
- `providers`: DataProvider, RawPayload, ImportBatch, ImportItem, ImportError, ProviderEntityMapping;
- `odds`: Bookmaker, Market, Selection, OddsSnapshot;
- `statistics`: TeamMatchStatistics, TeamRatingSnapshot;
- `features`: FeatureDefinition, FeatureVersion, FeatureSetVersion, MatchFeatureSnapshot;
- `experiments`: Experiment, ExperimentRun, DatasetVersion;
- `models_registry`: PredictionModel, ModelVersion;
- `predictions`: Prediction;
- `strategies`: Strategy, StrategyVersion, StrategyEvaluation;
- `risk`: RiskPolicy, RiskDecision;
- `signals`: Signal;
- `backtesting`: BacktestRun, BacktestDecision, BacktestBet, BacktestMetric, BacktestEquityPoint;
- `bankroll`: Bankroll, BankrollAccount, BankrollTransaction;
- `paper_trading`: VirtualBet, VirtualBetSettlement;
- `notifications`: Subscription, Notification, DeliveryAttempt;
- `system`: JobExecution, AuditEvent.

## Field conventions

- UUID PK via `UUIDField(default=uuid.uuid4, editable=False)`;
- high-volume facts may use BigAutoField;
- DecimalField for odds/probability/money;
- DateTimeField with `USE_TZ=True`;
- JSONField only where approved;
- DB constraints declared in `Meta.constraints`;
- indexes declared explicitly;
- no business workflows in `save()`;
- immutable models protected in services/admin, with DB triggers considered only after need.

## Foreign-key deletion

- reference dictionaries: `PROTECT`;
- immutable facts: `PROTECT`;
- subordinate technical rows: `CASCADE` only inside clear aggregate;
- optional enrichment: `SET_NULL`.

Hard-delete of match/team/strategy versions is prohibited after downstream use.
