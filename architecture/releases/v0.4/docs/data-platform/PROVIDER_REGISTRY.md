# Provider Registry

## Provider Types

- HISTORICAL_FILE;
- FIXTURE_API;
- RESULT_API;
- ODDS_FILE;
- TEAM_RATING;
- WEATHER;
- GEOCODER;
- MANUAL_UPLOAD;
- EXPERIMENTAL_SCRAPER.

## Provider Capability

Каждая capability описывается отдельно:

- MATCHES;
- RESULTS;
- ODDS;
- STATISTICS;
- RATINGS;
- WEATHER;
- GEOGRAPHY.

## Provider Status

- ACTIVE;
- DEGRADED;
- PAUSED;
- DISABLED;
- EXPERIMENTAL;
- RETIRED.

## Required Metadata

- code;
- name;
- type;
- capabilities;
- base endpoint/reference;
- authentication type;
- rate-limit policy;
- attribution;
- terms reviewed at;
- parser versions;
- health status.

## Policy

Provider не становится обязательным только потому, что он доступен.

Обязательный pipeline MVP:

1. Football-Data.co.uk;
2. football-data.org Free;
3. ClubElo.

Optional providers не должны блокировать prediction pipeline.
