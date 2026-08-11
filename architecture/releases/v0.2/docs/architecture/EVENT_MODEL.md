# Event Model

Domain events:
- ProviderImportStarted;
- ProviderImportCompleted;
- ProviderImportFailed;
- MatchCreated;
- MatchScheduleChanged;
- MatchFinished;
- OddsSnapshotRecorded;
- StatisticsSnapshotRecorded;
- FeatureSnapshotBuilt;
- PredictionCreated;
- StrategyEvaluated;
- SignalCreated;
- SignalRejectedByRisk;
- VirtualBetPlaced;
- VirtualBetSettled;
- BankrollChanged;
- NotificationQueued;
- NotificationDelivered.

Правила:
- события описывают факт в прошедшем времени;
- payload содержит ids и минимальную metadata;
- большие данные не вкладываются в event;
- повторная обработка безопасна;
- PostgreSQL остаётся source of truth;
- на MVP достаточно внутренней event abstraction и Celery, Kafka не требуется.
