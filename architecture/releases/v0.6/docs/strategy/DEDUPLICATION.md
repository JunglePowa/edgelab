# Deduplication

## Candidate key

```text
match
+ market
+ selection
+ strategy_version
+ decision_window
```

## Policies

- KEEP_FIRST;
- KEEP_LATEST;
- KEEP_BEST_ODDS;
- SUPERSEDE_ON_NEW_PREDICTION.

## Default

KEEP_LATEST before risk evaluation.

## Concurrent evaluation

Unique constraint plus transactional creation.

## Multiple strategies

Different strategy versions may create separate candidates, but Portfolio/Risk may merge exposure later.
