# EdgeLab v0.4 — Data Platform Blueprint

Архитектурный релиз Data Platform.

## Цель

Определить, как EdgeLab:

- подключает бесплатные источники;
- получает и сохраняет RAW-данные;
- нормализует сущности;
- сопоставляет команды и матчи;
- импортирует исторические коэффициенты;
- обеспечивает идемпотентность;
- обрабатывает ошибки и повторы;
- оценивает качество и свежесть данных;
- оркестрирует фоновые задания;
- сохраняет lineage до исходного payload.

## Важное ограничение

v0.4 не содержит production-кода. Это спецификация для будущей реализации Codex.

## Основной стек источников

- Football-Data.co.uk;
- football-data.org Free;
- ClubElo;
- Open-Meteo optional;
- OpenStreetMap/Nominatim optional;
- Understat experimental;
- FBref manual research only.

## Содержимое

- provider architecture;
- RAW/NORMALIZED pipeline;
- provider contracts;
- Football-Data import specification;
- entity resolution;
- match identity;
- idempotency;
- retries and rate limits;
- data quality;
- orchestration;
- observability;
- runbooks;
- ADR;
- diagrams;
- prompt for v0.5.

## Статус

Версия: `0.4.0`

Следующий этап: v0.5 Research Platform.
