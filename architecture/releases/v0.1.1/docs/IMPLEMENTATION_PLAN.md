# Implementation Plan

## A. Historical foundation

1. Football-Data.co.uk downloader.
2. Checksum и ImportBatch.
3. Declarative column mappings.
4. Results normalization.
5. Odds normalization.
6. Regression dataset.
7. Воспроизведение существующего Over 2.5 backtest.

## B. Current matches

1. football-data.org client.
2. API key через environment.
3. Throttling.
4. Fixture sync.
5. Status sync.
6. Settlement.

## C. Club strength

1. ClubElo client.
2. Alias matching.
3. Historical lookup до kickoff.
4. Feature snapshot.
5. Missing-value fallback.

## D. Geography

1. Stadium/location directory.
2. One-time geocoding.
3. Permanent cache.
4. Haversine distance.

## E. Weather experiment

1. Малый исторический sample.
2. Temperature/wind/precipitation.
3. Ablation test.
4. Удалить признаки без устойчивого улучшения.

## Definition of Done

- adapters isolated;
- RAW traceable;
- imports idempotent;
- aliases reviewable;
- optional source не блокирует pipeline;
- rate limits соблюдаются;
- baseline работает без scraping.
