# ADR-019: Provider DTO Boundary

Status: Accepted

## Decision

Adapters return provider DTO, not Django models or domain entities.

## Consequences

- provider isolation;
- easier tests;
- explicit normalization layer.
