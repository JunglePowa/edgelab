# Implementation Roadmap

## Phase 00 — Foundation

- Django project;
- settings split;
- PostgreSQL;
- Redis;
- Celery;
- Docker Compose;
- pytest;
- Ruff;
- mypy;
- pre-commit;
- JSON logging;
- health/readiness;
- CI.

## Phase 01 — Core Football Domain

- countries;
- competitions;
- seasons;
- teams;
- matches;
- results;
- provider mappings;
- admin.

## Phase 02 — Historical Import

- RAW payload;
- ImportBatch;
- Football-Data mappings;
- importer;
- team aliases;
- idempotent reprocessing;
- import reports.

## Phase 03 — Odds Domain

- markets;
- selections;
- bookmakers/aggregators;
- odds snapshots;
- decision-time selectors;
- margin normalization.

## Phase 04 — Features

- rolling goals;
- Over 2.5 rate;
- home/away metrics;
- rest days;
- ClubElo;
- immutable snapshots.

## Phase 05 — Research Baselines

- DatasetVersion;
- ExperimentRun;
- market baseline;
- rule baseline;
- logistic regression;
- temporal validation;
- calibration.

## Phase 06 — Prediction and Strategy

- Prediction;
- Value Engine;
- typed Strategy DSL;
- eligibility;
- Signal Candidate.

## Phase 07 — Backtesting and Risk

- chronological replay;
- Fixed Percent;
- ledger;
- metrics;
- Monte Carlo optional;
- quality gates.

## Phase 08 — Paper Trading

- virtual bankroll;
- virtual bets;
- settlement;
- reconciliation;
- auto-pause.

## Phase 09 — Application Interfaces

- DRF;
- OpenAPI;
- Django Admin UX;
- Telegram;
- dashboard.

## Phase 10 — Production Hardening

- monitoring;
- backups;
- security review;
- performance;
- deployment;
- runbooks.

## Promotion rule

Переход к следующей фазе возможен только после:

- Definition of Done;
- green tests;
- migration review;
- documentation update;
- explicit user approval.
