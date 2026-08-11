# Data Engineering Standard

## Pipeline

RAW → VALIDATED → NORMALIZED → FEATURES.

## Требования

- idempotency;
- lineage;
- checksum;
- schema version;
- quarantine invalid rows;
- data-quality report;
- deterministic reprocessing.

## Provider adapters

Не содержат domain decisions.
