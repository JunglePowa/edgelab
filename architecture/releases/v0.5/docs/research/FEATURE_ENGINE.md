# Feature Engine

## Вход

- match_id;
- decision_time;
- feature_set_version;
- build_policy.

## Выход

Immutable MatchFeatureSnapshot.

## Группы признаков

- historical form;
- home/away splits;
- ClubElo/internal Elo;
- rest and schedule;
- market probabilities and overround;
- league context;
- optional geography and weather.

## Temporal rule

```text
dependency_observed_at <= decision_time
```

## Алгоритм

1. Resolve dependencies.
2. Build execution graph.
3. Fetch eligible source data.
4. Calculate typed values.
5. Attach missing reasons.
6. Attach lineage.
7. Persist immutable snapshot.
