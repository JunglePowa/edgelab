# football-data.org Free Synchronization

## Scope

- competitions;
- teams;
- fixtures;
- match status;
- kickoff updates;
- results;
- standings optional.

## Rate-limit handling

- centralized limiter;
- no uncontrolled parallel requests;
- Retry-After support;
- per-provider queue;
- daily request budget.

## Synchronization policy

### Fixtures

- long-range sync once daily;
- near-term sync more frequently;
- kickoff changes versioned.

### Results

- poll active match windows;
- stop polling final/cancelled matches;
- delayed reconciliation after match day.

## Mapping

Provider external IDs are saved in ProviderEntityMapping.

## Failure policy

If API unavailable:

- current sync marked stale;
- historical database remains valid;
- no destructive fallback;
- operational alert created.
