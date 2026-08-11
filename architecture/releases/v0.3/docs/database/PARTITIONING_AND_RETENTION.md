# Partitioning and Retention

## Partition candidates

### odds_snapshot

Primary candidate due to volume.

MVP: unpartitioned until measured volume exceeds operational threshold.

Target: RANGE partition by `observed_at` monthly or quarterly.

### import_item / import_error

Potential partition by `created_at` if row volume becomes large.

### job_execution / audit_event

RANGE partition by month after operational growth.

### backtest_equity_point

Partition by `backtest_run_id` is not natively useful. Prefer normal index and archive completed artifacts if volume rises.

## Retention classes

### Permanent

- matches and results;
- provider mappings;
- odds used by published backtests/signals;
- feature snapshots used by experiments;
- model/strategy versions;
- bankroll ledger;
- experiment conclusions.

### Long-term archive

- raw historical source files;
- completed backtest artifacts;
- model artifacts.

### Time-limited operational

- successful job logs: 90 days;
- detailed delivery attempts: 90 days;
- raw API responses not referenced by experiments: configurable 180–365 days;
- failed payloads: retain longer for diagnosis.

Deletion must never break lineage of promoted experiments or paper bets.
