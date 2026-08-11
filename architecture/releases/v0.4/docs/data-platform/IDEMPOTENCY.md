# Idempotency

## Import batch key

Combination of:

- provider;
- source reference;
- payload checksum;
- parser version;
- mapping version;
- import mode.

## Row key

- raw payload;
- row number/object path.

## Upsert rules

- normalized facts use stable business constraints;
- snapshots append only;
- immutable results corrected by version/audit;
- duplicate delivery does not duplicate domain event.

## Task idempotency key

Examples:

```text
provider-sync:{provider}:{date-window}:{version}
feature-build:{match}:{decision-time}:{feature-set}
settlement:{virtual-bet}:{result-version}
```

## Concurrency

Use:

- unique constraints;
- transaction.atomic;
- advisory lock or distributed lock where needed;
- select_for_update for ledger-critical actions.
