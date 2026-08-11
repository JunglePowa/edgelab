# Decision-Time Odds Selection

## Policy input

- provider/bookmaker scope;
- decision time;
- maximum age;
- preferred aggregation;
- market;
- selection.

## Selection rule

Choose latest eligible snapshot:

```text
observed_at <= decision_time
```

and:

```text
decision_time - observed_at <= max_age
```

## Aggregation policies

- SPECIFIC_BOOKMAKER;
- MARKET_AVERAGE;
- MARKET_MEDIAN;
- BEST_AVAILABLE;
- PROVIDER_AGGREGATE.

## BEST_AVAILABLE warning

Best available odds require realistic bookmaker availability and cannot be assumed without execution support.

## Closing policy

Closing odds are a separate decision policy, mainly for historical analysis and CLV.
