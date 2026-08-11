# Football-Data.co.uk Import Specification

## Scope

Импорт исторических:

- fixtures;
- final scores;
- selected match statistics;
- 1X2 odds;
- Over/Under odds;
- opening/closing aggregates when present.

## Discovery

File discovery uses explicit competition-season mapping.

Не угадывать URL без конфигурации.

## Column Mapping

Mapping versioned.

Пример:

```yaml
provider: football_data_uk
competition: ENG_PREMIER_LEAGUE
season: 2024_2025
columns:
  date: Date
  home_team: HomeTeam
  away_team: AwayTeam
  home_goals: FTHG
  away_goals: FTAG
  over_2_5_avg: Avg>2.5
  under_2_5_avg: Avg<2.5
  over_2_5_closing_avg: AvgC>2.5
  under_2_5_closing_avg: AvgC<2.5
```

## Rules

- отсутствие optional column не ломает batch;
- обязательные колонки зависят от import mode;
- каждая строка получает source row number;
- исходное значение сохраняется;
- decimal parsing locale-safe;
- пустые коэффициенты становятся missing, не 0;
- invalid odds quarantine row;
- duplicate row detection documented.

## Decision-time limitation

Closing odds используются только для:

- retrospective market comparison;
- CLV;
- стратегии с decision policy `closing`.

Нельзя использовать closing odds для более раннего сигнала.

## Import modes

- VALIDATE_ONLY;
- DRY_RUN;
- UPSERT;
- REPROCESS_RAW;
- RECONCILE.

## Output report

- total rows;
- imported;
- updated;
- skipped;
- quarantined;
- errors by type;
- missing columns;
- unmatched teams;
- duplicated matches.
