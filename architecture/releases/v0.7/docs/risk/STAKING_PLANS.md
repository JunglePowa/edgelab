# Staking Plans

## Flat Stake

Фиксированная сумма.

## Fixed Percent

```text
stake = bankroll_basis × percent
```

Default: 1%.

## Fractional Kelly

```text
b = odds - 1
q = 1 - p
f = (b*p - q) / b
stake = bankroll × max(0,f) × fraction
```

Требует calibrated probability и жёсткого cap.

## Limited Recovery Progression

Только experimental.

Обязательны:

- max steps;
- max cycle loss;
- max bankroll percent;
- stop-loss;
- reset rule.

Бесконечный мартингейл запрещён.
