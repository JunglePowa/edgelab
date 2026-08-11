# Integrity, Correction and Deletion

## Corrections

Historical correction does not silently overwrite immutable data.

Examples:

- corrected result: new version/audit event, canonical pointer updated;
- invalid odds: mark quality INVALID or SUPERSEDED;
- feature bug: create new feature version and rebuild snapshot;
- strategy update: new StrategyVersion.

## Deletion

### Forbidden hard-delete after use

- match;
- result;
- odds snapshot referenced by decision;
- feature snapshot;
- prediction;
- strategy/model versions;
- signal;
- bankroll transaction;
- completed backtest.

### Allowed cleanup

- unreferenced temporary raw payload after retention;
- abandoned draft configuration;
- expired operational logs according to retention.

## Reconciliation

Bankroll cached balance must equal ledger sum. Add scheduled reconciliation and alert on mismatch.
