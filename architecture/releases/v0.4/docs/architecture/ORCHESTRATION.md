# Data Platform Orchestration

## MVP orchestration

Django + Celery + Redis.

## Queues

- provider_fetch;
- raw_parse;
- normalize;
- reconciliation;
- data_quality;
- notifications.

## Scheduled jobs

- discover historical files;
- sync fixtures;
- sync results;
- import ClubElo;
- stale data check;
- retry failed batches;
- quality report;
- archive RAW metadata.

## Task design

Celery task:

- validates input;
- obtains idempotency lock;
- calls service;
- records JobExecution;
- emits metrics;
- classifies failure.

Business logic remains in services.

## Workflow

```text
Fetch
→ Persist RAW
→ Parse
→ Resolve
→ Normalize
→ Quality Gate
→ Publish events
```

## Parallelism

Parallelize by:

- provider;
- competition;
- season;
- date range.

Do not parallelize uncontrolled requests to rate-limited APIs.
