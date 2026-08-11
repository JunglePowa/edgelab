# Temporal Validation

## Forbidden

- random primary split;
- shuffle before split;
- future-fitted preprocessing;
- future competition averages;
- selecting filters on test set.

## Recommended

```text
Train S1 → Validate S2
Train S1-S2 → Validate S3
Train S1-S3 → Validate S4
Train/Validate S1-S4 → Final Test S5
```

The final test set is used once. Repeated tuning turns it into validation.
