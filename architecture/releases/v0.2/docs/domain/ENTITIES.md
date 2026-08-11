# Entities

## Competition
Country, Competition, Season, Round.

## Team
Team, TeamAlias, Venue, TeamVenueAssignment.

## Match
Match, MatchParticipant, MatchResult, MatchStatusHistory.

Инварианты Match:
- home_team != away_team;
- kickoff timezone-aware;
- не более одного финального результата;
- перенос сохраняет историю kickoff.

## Odds
Bookmaker, OddsAggregator, Market, Selection, OddsSnapshot.

Инварианты OddsSnapshot:
- decimal odds > 1;
- observed_at обязателен;
- snapshot immutable.

## Statistics
MatchStatisticsSnapshot, TeamMatchStatistics, TeamRatingSnapshot.

## Provider
DataProvider, ProviderEntityMapping, ImportBatch, ImportItem, ImportError, RawPayload.

## Feature
FeatureDefinition, FeatureVersion, FeatureSetVersion, MatchFeatureSnapshot, FeatureValue.

## Experiment
Experiment, ExperimentRun, DatasetVersion, ExperimentConclusion.

## Prediction
PredictionModel, ModelVersion, Prediction, PredictionExplanation.

## Strategy
Strategy, StrategyVersion, StrategyEvaluation.

## Signal
Signal, SignalStatusHistory.

## Backtest
BacktestRun, BacktestDecision, BacktestBet, BacktestMetric, BacktestEquityPoint.

## Risk
StakingPlan, StakingPlanVersion, RiskPolicy, ExposureSnapshot.

## Paper Trading
Bankroll, BankrollAccount, BankrollTransaction, VirtualBet, VirtualBetSettlement.

## Notification
Subscription, Notification, DeliveryAttempt.
