# Dataset Builder

## Input

- competitions and seasons;
- date range;
- target market;
- decision-time policy;
- feature set version;
- label definition;
- quality rules.

## Row grain

```text
match + decision_time + market target
```

## Label for Over 2.5

```text
1 if final_home_goals + final_away_goals >= 3 else 0
```

## Output

Immutable DatasetVersion with manifest, checksum, row count, feature schema, target distribution, lineage and exclusions report.
