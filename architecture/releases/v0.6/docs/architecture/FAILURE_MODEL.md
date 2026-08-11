# Failure Model

## Prediction failures

- feature unavailable;
- artifact unavailable;
- calibration failure;
- incompatible schema;
- temporal violation.

## Market failures

- no eligible odds;
- stale odds;
- incomplete binary market;
- invalid odds;
- suspended market.

## Strategy failures

- invalid config;
- unknown field;
- type mismatch;
- incompatible model;
- duplicate candidate.

## Handling

- classify;
- persist;
- do not retry permanent failures;
- alert on systemic failures;
- never silently downgrade.
