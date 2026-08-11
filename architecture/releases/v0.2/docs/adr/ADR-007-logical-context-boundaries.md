# ADR-007: Logical Context Boundaries

Status: Accepted

Использовать отдельные bounded contexts внутри Django modular monolith. Cross-context foreign keys допустимы, но изменение данных выполняется через сервис владельца.
