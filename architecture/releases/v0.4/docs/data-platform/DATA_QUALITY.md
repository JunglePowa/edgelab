# Data Quality

## Dimensions

- completeness;
- validity;
- consistency;
- uniqueness;
- freshness;
- temporal correctness;
- mapping confidence;
- provenance completeness.

## Checks

### Match

- two distinct teams;
- competition and season;
- valid kickoff;
- one final result;
- score non-negative.

### Odds

- odds > 1;
- valid market/selection;
- observed_at present when required;
- no future observed_at relative to received_at beyond tolerance.

### Provider mapping

- one active external mapping per provider/entity;
- no conflicting internal targets.

## Quality issue severity

- INFO;
- WARNING;
- ERROR;
- BLOCKING.

## Quality gates

Prediction may be blocked if:

- match identity unresolved;
- decision odds missing;
- required feature source stale;
- result conflict unresolved;
- temporal violation detected.

## Data quality score

Score is explanatory, not a substitute for hard blocking rules.
