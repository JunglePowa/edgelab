# Value Engine

## Inputs

- calibrated model probability;
- offered odds;
- normalized market probability;
- quality status;
- decision time.

## Outputs

- edge percentage points;
- expected return;
- model fair odds;
- market fair odds;
- confidence metadata;
- value status;
- rejection reasons.

## Edge

```text
edge_pp = model_probability - market_probability
```

## Expected Return

```text
expected_return = model_probability * offered_odds - 1
```

## Value status

- POSITIVE;
- NEUTRAL;
- NEGATIVE;
- INSUFFICIENT_DATA;
- BLOCKED_QUALITY;
- STALE_ODDS.

## Rule

Positive edge without positive expected return is not sufficient.
