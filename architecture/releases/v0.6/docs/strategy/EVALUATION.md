# Strategy Evaluation

## Input

- StrategyVersion;
- Prediction;
- MarketEvaluation;
- strategy-safe feature view;
- quality metadata.

## Output

- passed;
- condition results;
- evaluated_at;
- configuration hash;
- signal candidate reference;
- rejection reasons.

## Condition result

Stores:

- field;
- operator;
- configured value;
- actual value;
- pass/fail;
- message.

## Determinism

Same inputs and strategy version must produce same evaluation.
