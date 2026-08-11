# Prediction Lifecycle

## States

- REQUESTED;
- FEATURES_PENDING;
- READY_TO_INFER;
- CREATED;
- REJECTED_DATA_QUALITY;
- SUPERSEDED;
- EXPIRED;
- FAILED.

## Identity

Prediction уникален по:

```text
match
+ decision_time
+ target_market
+ model_version
+ feature_snapshot
```

## Required fields

- match;
- target market;
- decision time;
- feature snapshot;
- model version;
- raw probability;
- calibrated probability;
- created_at;
- artifact checksum;
- explanation reference;
- data quality status.

## Expiration

Prediction истекает при:

- kickoff;
- критическом изменении kickoff;
- изменении decision-time odds policy;
- новом обязательном feature snapshot;
- model version deactivation.

## Superseding

Новый prediction не удаляет старый.
