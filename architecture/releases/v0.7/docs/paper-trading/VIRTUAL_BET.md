# Virtual Bet

Lifecycle:

```text
DRAFT → RESERVED → PENDING → WON/LOST/VOID
```

Дополнительные состояния:

- CANCELLED;
- SETTLEMENT_BLOCKED;
- CORRECTED.

Создание защищено idempotency key.
