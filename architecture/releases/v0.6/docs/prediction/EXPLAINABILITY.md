# Explainability

## Explanation levels

### Model explanation

- coefficients;
- SHAP-like contributions where supported;
- rule contributions;
- baseline comparison.

### Market explanation

- source odds;
- normalization method;
- overround;
- selected snapshot.

### Strategy explanation

- every condition;
- observed value;
- expected threshold;
- pass/fail.

### Quality explanation

- missing features;
- stale sources;
- warnings.

## Example

```text
Prediction: 61.4%

Market baseline: 53.2%
Rolling goals contribution: +3.1 pp
Home/away profile: +1.8 pp
Elo profile: +0.7 pp
League profile: +1.2 pp
Calibration adjustment: +1.4 pp
```

Contributions are explanatory and model-specific.
