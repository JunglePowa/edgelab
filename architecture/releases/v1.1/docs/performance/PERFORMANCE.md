# Performance Rules

## Measure first

Оптимизация только после профилирования.

## Targets

Документировать SLO для:

- API latency;
- provider sync;
- feature build;
- prediction;
- backtest;
- queue lag.

## Data access

- indexes под реальные queries;
- avoid full scans;
- batch processing;
- chunked iteration;
- materialized views для аналитики при необходимости.

## Background jobs

- bounded batches;
- retry budgets;
- queue separation;
- backpressure.
