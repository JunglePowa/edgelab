# EdgeLab v0.7 Prompt — Risk, Backtesting & Paper Trading

Изучи v0.1–v0.6.

Подготовь v0.7 без production-кода.

Обязательные артефакты:

1. Risk Engine;
2. exposure model;
3. bankroll ledger;
4. staking plan interface;
5. Flat Stake;
6. Fixed Percent;
7. Fractional Kelly;
8. Limited Recovery Progression;
9. portfolio constraints;
10. stop-loss and pause rules;
11. Backtesting Engine;
12. chronology;
13. settlement;
14. ROI/yield/CLV/drawdown/streak metrics;
15. Monte Carlo simulation;
16. Paper Trading;
17. virtual bet lifecycle;
18. reconciliation;
19. automatic strategy disable;
20. diagrams, examples and ADR.

Важно:

- Limited Recovery Progression только experimental;
- no infinite martingale;
- paper trading before real betting;
- ledger is source of truth;
- backtest uses same prediction and strategy services;
- decision-time odds only.

Не проектируй Telegram/UI подробно.
Не переходи к v0.8.
