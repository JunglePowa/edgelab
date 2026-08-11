# Observability

## Logs

Structured fields:

- correlation_id;
- job_execution_id;
- provider_code;
- import_batch_id;
- raw_payload_id;
- competition;
- season;
- operation;
- attempt;
- duration_ms;
- status.

## Metrics

- provider requests;
- provider latency;
- provider error rate;
- import rows/sec;
- import error count;
- unmatched teams;
- duplicate matches;
- stale fixtures;
- quality blocking issues;
- batch duration;
- retry count.

## Health

### Liveness

Process is running.

### Readiness

- database available;
- Redis available;
- migrations current;
- mandatory provider state not blocking.

External provider failure should not always make web readiness fail.

## Alerts

- mandatory provider stale;
- repeated schema drift;
- result conflict;
- high unmatched ratio;
- batch stuck;
- queue backlog.
