# ADR-018: RAW Payloads Are Immutable

Status: Accepted

## Decision

RAW payloads and files are never edited in place.

## Consequences

- full lineage;
- safe parser reprocessing;
- storage growth;
- retention required.
