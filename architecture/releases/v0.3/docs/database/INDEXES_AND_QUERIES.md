# Indexes and Query Patterns

## Critical queries

### Latest odds before decision time

```sql
SELECT ...
FROM odds_snapshot
WHERE match_id = :match
  AND selection_id = :selection
  AND observed_at <= :decision_time
  AND quality_status = 'VALID'
ORDER BY observed_at DESC
LIMIT 1;
```

Index:

```text
(match_id, selection_id, observed_at DESC)
INCLUDE (odds, bookmaker_id, provider_id, quality_status)
```

Partial variant on `quality_status='VALID'` is recommended.

### Team historical matches before cutoff

Index:

- match(home_team_id,current_kickoff_at DESC);
- match(away_team_id,current_kickoff_at DESC);
- partial index for status FINISHED.

### Feature snapshot lookup

Unique/index:

- `(match_id, decision_time, feature_set_version_id, build_version)`.

### Signals for day

Index:

- `(decision_time DESC, status)`;
- `(match_id, strategy_version_id)`.

### Unsettled virtual bets

Partial index:

- `(match_id, status)` WHERE status IN ('PLACED','PENDING_SETTLEMENT').

### Import batch monitoring

- `(provider_id, started_at DESC)`;
- `(status, started_at DESC)`.

## GIN indexes

Avoid default GIN on every JSONB column. Add only after measured query demand.

Candidates:

- strategy configuration for admin/search;
- feature values only for research exploration, not critical request path.

## Statistics

Run ANALYZE after large historical imports. For massive bulk import, use staged COPY and post-load indexes where appropriate.
