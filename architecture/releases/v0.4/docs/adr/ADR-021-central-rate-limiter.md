# ADR-021: Central Provider Rate Limiter

Status: Accepted

## Decision

Rate limits are enforced centrally per provider, not ad hoc inside tasks.

## Consequences

- predictable quota usage;
- less provider blocking;
- shared infrastructure needed.
