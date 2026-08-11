# Offline Prediction Flow

```text
Backtest match/time
→ historical FeatureSnapshot
→ historical eligible odds
→ ModelVersion inference
→ calibration
→ Prediction
→ Value
→ Strategy evaluation
→ simulated decision
```

Offline flow must not call current-data selectors.
