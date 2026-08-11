# Data Layers

## RAW

Неизменяемая копия входа:

- файл или JSON;
- URL/endpoint;
- headers;
- received_at;
- checksum;
- parser version;
- ImportBatch.

## NORMALIZED

Единая внутренняя модель:

- Competition;
- Season;
- Team;
- Match;
- Result;
- OddsSnapshot;
- TeamRating;
- WeatherObservation.

## FEATURES

Производные признаки:

- rolling goals;
- over rate;
- Elo difference;
- rest days;
- travel distance;
- market probability;
- weather indicators.

## Lineage

```text
RAW
→ mapping version
→ normalized records
→ feature builder version
→ feature snapshot
→ model version
→ prediction
→ strategy version
→ signal
→ paper bet
```
