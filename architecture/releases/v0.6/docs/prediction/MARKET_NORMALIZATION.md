# Market Probability Normalization

## Decimal odds

Базовая implied probability:

```text
q_i = 1 / odds_i
```

## Binary market overround

```text
overround = q_over + q_under
```

## Proportional normalization

```text
p_over = q_over / overround
p_under = q_under / overround
```

## Alternative methods

Допускаются versioned methods:

- PROPORTIONAL;
- POWER;
- SHIN;
- ADDITIVE.

## Requirements

Каждая normalization version хранит:

- method;
- parameters;
- source selections;
- missing policy;
- checksum.

## Missing opposite side

Если доступен только Over:

- использовать raw implied probability только как отдельный low-quality benchmark;
- не называть её margin-adjusted;
- eligibility strategy может блокировать такой рынок.
