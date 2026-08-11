# Risk Engine

Поток:

```text
Signal Candidate
→ bankroll check
→ staking plan
→ exposure limits
→ correlation limits
→ stop rules
→ approve/reduce/reject
```

Результаты:

- APPROVED;
- REDUCED_STAKE;
- REJECTED;
- STRATEGY_PAUSED.

Каждое решение хранит policy version, stake, exposure before/after и причины.
