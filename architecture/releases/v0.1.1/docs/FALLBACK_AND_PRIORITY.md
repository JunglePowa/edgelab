# Provider Priority and Fallback

Fallback не должен незаметно смешивать данные разного качества. Каждое значение хранит provenance.

## Fixtures

1. football-data.org;
2. verified manual CSV.

## Historical results

1. Football-Data.co.uk;
2. football-data.org;
3. verified manual import.

## Historical odds

1. Football-Data.co.uk;
2. verified manual dataset;
3. значение отсутствует.

Запрещено восстанавливать отсутствующий коэффициент догадкой.

## Team strength

1. ClubElo;
2. internal Elo;
3. league baseline.

## Weather

1. Open-Meteo;
2. no weather feature.

## xG

1. optional experimental adapter;
2. no xG.

Baseline не зависит от xG.
