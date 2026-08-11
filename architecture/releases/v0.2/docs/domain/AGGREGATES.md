# Aggregates

## Match Aggregate
Root: Match. Включает participants, status, final result и status history.

Odds, features и predictions не входят в Match Aggregate из-за отдельного жизненного цикла и объёма.

## Import Aggregate
Root: ImportBatch. Raw payload reference, items, errors, counters и status.

## Odds Aggregate
Root: OddsSnapshot. Snapshots immutable.

## Feature Aggregate
Root: MatchFeatureSnapshot. Decision time, feature set version, values и lineage.

## Experiment Aggregate
Root: Experiment. Completed ExperimentRun immutable.

## Model Aggregate
Root: ModelVersion. Algorithm, parameters, artifact, training dataset, metrics и checksum.

## Strategy Aggregate
Root: StrategyVersion. Typed configuration, conditions, target market и hash.

## Backtest Aggregate
Root: BacktestRun. Immutable config, decisions, bets, metrics, equity curve и artifacts.

## Bankroll Aggregate
Root: BankrollAccount. Баланс является производным от immutable ledger transactions.

## Virtual Bet Aggregate
Root: VirtualBet. Signal, stake, taken odds, status и settlement.

## Signal Aggregate
Root: Signal. Prediction, strategy evaluation, risk decision и explanation.
