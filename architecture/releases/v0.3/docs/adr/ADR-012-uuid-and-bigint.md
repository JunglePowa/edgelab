# ADR-012: UUID for Domain Identity, Bigint for High-Volume Facts

Status: Accepted

Domain entities and immutable versions use UUID. High-volume append-only child/fact tables may use bigint identity.

This avoids exposing sequential domain IDs while keeping indexes compact for odds/import rows.
