# ADR-013: Hybrid Feature Storage

Status: Accepted

MVP stores one JSONB values object per feature snapshot, backed by a versioned Feature Set schema.

Frequently queried promoted features may later be materialized. An EAV row per feature is rejected for MVP due to row explosion and complex reads.
