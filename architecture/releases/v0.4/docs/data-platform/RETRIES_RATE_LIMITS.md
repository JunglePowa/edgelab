# Retries and Rate Limits

## Retry classes

### Temporary

- timeout;
- connection reset;
- HTTP 5xx;
- temporary DNS.

Retry with exponential backoff and jitter.

### Rate limit

- HTTP 429;
- provider quota.

Honor Retry-After.

### Permanent

- 400 schema error;
- authentication failure;
- unsupported resource;
- invalid payload.

Do not retry automatically.

## Retry budget

Every job has:

- max attempts;
- max elapsed time;
- next retry at;
- final failure status.

## Circuit breaker

Provider may switch to DEGRADED/PAUSED after repeated failures.

## Rate limiter

Centralized per provider.

Metrics:

- requests;
- rejected;
- delayed;
- quota remaining;
- average latency.
