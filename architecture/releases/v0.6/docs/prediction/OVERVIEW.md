# Prediction Platform Overview

## Поток

```text
Match + Decision Time
→ Feature Snapshot
→ Model Version
→ Raw Probability
→ Calibration
→ Prediction
→ Market Probability
→ Value Evaluation
→ Strategy Evaluation
→ Signal Candidate
```

## Offline mode

Используется для:

- экспериментов;
- backtest;
- model comparison;
- validation.

## Online mode

Используется для:

- будущих матчей;
- paper trading;
- scheduled recalculation.

## Общие требования

- одинаковая feature logic;
- одинаковая model artifact;
- одинаковая calibration;
- одинаковая market normalization;
- полная lineage.
