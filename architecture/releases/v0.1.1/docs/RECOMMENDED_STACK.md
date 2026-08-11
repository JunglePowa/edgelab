# Recommended Free Stack

## MVP baseline

### Historical results and odds
**Football-Data.co.uk**

### Current fixtures and results
**football-data.org Free**

### Team strength
**ClubElo**

## Optional enrichment

- Open-Meteo: только после ablation test.
- OpenStreetMap/Nominatim: one-time enrichment с постоянным кэшем.
- Understat: experimental adapter.
- FBref: manual research only.

## Минимальный набор признаков для ТБ 2.5

- competition;
- season;
- kickoff;
- teams;
- final score;
- over/under odds;
- 1X2 odds;
- Elo до kickoff;
- rolling goals for/against;
- home/away splits;
- rest days.

Первая rule-based и logistic модели должны работать без xG.
