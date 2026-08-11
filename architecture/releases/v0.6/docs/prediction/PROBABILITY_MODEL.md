# Probability Model

## Probability outputs

Модель должна возвращать:

- raw_probability;
- calibrated_probability;
- uncertainty metadata;
- model diagnostics.

## Valid range

```text
0 <= probability <= 1
```

## Precision

Хранить Decimal-compatible representation или numeric с документированной точностью.

## Target

Для Over 2.5:

```text
P(total_goals >= 3)
```

## Binary complement

Для одного бинарного рынка:

```text
P(under) = 1 - P(over)
```

Только если рынок определён как взаимодополняющий без push outcome.
