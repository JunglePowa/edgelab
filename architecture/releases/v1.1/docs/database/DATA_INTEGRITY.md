# Data Integrity

## Обязательные принципы

- immutable snapshots;
- explicit provenance;
- unique idempotency keys;
- ledger consistency;
- temporal constraints;
- provider IDs через mapping.

## Corrections

Исторические исправления:

- не удаляют source fact;
- создают новую version/correction;
- попадают в audit.
