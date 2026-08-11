# Logical ER Blueprint

## Core

Country 1-* Competition; Competition 1-* Season; Season 1-* Match; Match 1-2 MatchParticipant; Team 1-* MatchParticipant; Match 1-0..1 MatchResult.

## Providers

DataProvider 1-* ImportBatch; ImportBatch 1-* ImportItem; ImportBatch 1-* ImportError; RawPayload 1-* ImportBatch; DataProvider 1-* ProviderEntityMapping.

## Odds

Match 1-* OddsSnapshot; Market 1-* Selection; Selection 1-* OddsSnapshot; Bookmaker/Aggregator 1-* OddsSnapshot.

## Features

FeatureDefinition 1-* FeatureVersion; FeatureSetVersion *-* FeatureVersion; Match 1-* MatchFeatureSnapshot; MatchFeatureSnapshot 1-* FeatureValue.

## Models and experiments

PredictionModel 1-* ModelVersion; ModelVersion 1-* Prediction; MatchFeatureSnapshot 1-* Prediction; Experiment 1-* ExperimentRun; DatasetVersion, ModelVersion и StrategyVersion связаны с ExperimentRun.

## Strategy and signal

Strategy 1-* StrategyVersion; StrategyVersion 1-* StrategyEvaluation; Prediction 1-* StrategyEvaluation; StrategyEvaluation 1-0..1 Signal.

## Backtest

BacktestRun 1-* BacktestDecision; BacktestDecision 1-0..1 BacktestBet; BacktestRun 1-* Metric и EquityPoint.

## Paper trading

Bankroll 1-* Account; Account 1-* Transaction; Signal 1-0..1 VirtualBet; VirtualBet 1-0..1 Settlement; Settlement 1-* Transaction.

## Rules

- immutable snapshots;
- ledger-based bankroll;
- external ids only through mappings;
- no provider fields in domain tables;
- versioned research objects;
- temporal fields on mutable observations.
