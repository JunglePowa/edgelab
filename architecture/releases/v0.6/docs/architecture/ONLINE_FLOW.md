# Online Prediction Flow

```text
Schedule
→ select upcoming matches
→ resolve decision time
→ build/resolve FeatureSnapshot
→ load ModelVersion
→ inference
→ calibration
→ persist Prediction
→ select OddsSnapshot
→ normalize market
→ Value Engine
→ evaluate active strategies
→ create SignalCandidates
→ send to Risk Engine
```

## Idempotency keys

- prediction key;
- market evaluation key;
- strategy evaluation key;
- signal candidate key.
