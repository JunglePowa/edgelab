# Strategy DSL

## Goals

- declarative;
- typed;
- safe;
- explainable;
- versioned;
- UI-compatible;
- no eval.

## Example

```yaml
strategy:
  code: portugal_over25_value
  target: OVER_2_5
  decision_policy: CLOSING

  compatibility:
    model_targets:
      - OVER_2_5
    competitions:
      - PT_PRIMEIRA_LIGA

  conditions:
    all:
      - field: offered_odds
        operator: BETWEEN
        value: [1.80, 2.00]

      - field: calibrated_probability
        operator: GTE
        value: 0.57

      - field: expected_return
        operator: GTE
        value: 0.04

      - field: data_quality_status
        operator: EQ
        value: PASS

  action:
    type: CREATE_SIGNAL_CANDIDATE
```

## Rule groups

- all;
- any;
- none.

Nested groups allowed with depth limit.
