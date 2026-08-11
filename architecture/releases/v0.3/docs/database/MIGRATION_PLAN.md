# Migration Order

## Migration 001 — system foundations

- UUID extension if needed;
- audit/user dependencies;
- common reference choices/check constraints.

## Migration 002 — competitions and teams

- country;
- competition;
- season;
- team;
- aliases;
- venue.

## Migration 003 — providers

- data_provider;
- raw_payload;
- import_batch;
- mapping.

## Migration 004 — matches

- match;
- result;
- schedule history.

## Migration 005 — market

- bookmaker;
- market;
- selection;
- odds_snapshot.

## Migration 006 — statistics and ratings

## Migration 007 — features

## Migration 008 — experiments and model registry

## Migration 009 — predictions, strategies, risk and signals

## Migration 010 — backtesting

## Migration 011 — bankroll and paper trading

## Migration 012 — notifications and operations

## Data migrations

Reference market/selection seed must be explicit, idempotent and reversible where possible.

Large historical imports are not Django data migrations. They run through importer commands/jobs.
