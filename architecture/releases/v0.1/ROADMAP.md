# EdgeLab Architecture Roadmap

## v0.1 Concept

Статус: completed by this package.

Результаты:

- vision;
- product scope;
- glossary;
- principles;
- C4 context;
- domain map;
- initial ADR;
- scope of v0.2.

## v0.2 Domain & Data Model

Нужно разработать:

- bounded contexts;
- aggregates;
- entities and value objects;
- ER diagram;
- temporal odds model;
- match identity;
- provider mapping;
- experiment registry;
- strategy versioning;
- data retention;
- uniqueness and idempotency constraints.

## v0.3 Data Platform

- provider contracts;
- Football-Data importer;
- import batches;
- validation;
- alias resolution;
- raw payload storage;
- data quality metrics.

## v0.4 Research Platform

- feature definitions;
- feature snapshots;
- experiment lifecycle;
- dataset builder;
- model registry;
- reproducibility metadata.

## v0.5 Backtesting

- event chronology;
- decision-time policy;
- settlement;
- metrics;
- equity curve;
- regression datasets;
- out-of-sample workflow.

## v0.6 Decision & Risk

- value engine;
- strategy DSL;
- risk limits;
- staking plans;
- portfolio exposure;
- stop criteria.

## v0.7 Application Interfaces

- Django Admin;
- REST API;
- Telegram;
- operational monitoring.

## v1.0 Ready for Implementation

Архитектура считается готовой, когда:

- модель данных согласована;
- все основные потоки описаны;
- API boundaries определены;
- backtest methodology формализована;
- риски и stop criteria зафиксированы;
- phase prompts готовы для Codex.
