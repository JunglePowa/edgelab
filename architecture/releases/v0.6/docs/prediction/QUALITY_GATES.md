# Prediction Quality Gates

## Blocking

Prediction blocked if:

- no eligible feature snapshot;
- model artifact checksum mismatch;
- critical feature missing;
- match identity unresolved;
- temporal violation;
- target incompatible;
- model status not candidate/active;
- calibration artifact missing when required.

## Warnings

- optional provider stale;
- low sample segment;
- high feature drift;
- missing optional features;
- market opposite side unavailable.

## Output

Every blocked prediction records explicit reason.
