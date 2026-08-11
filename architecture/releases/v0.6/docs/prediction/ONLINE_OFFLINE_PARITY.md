# Online / Offline Parity

## Principle

Backtest и online prediction должны использовать один и тот же prediction service contract.

## Shared components

- feature resolver;
- preprocessing;
- model artifact loader;
- calibration;
- target definition;
- prediction serializer.

## Differences

Offline:

- массовая обработка;
- исторические decision times;
- deterministic replay.

Online:

- freshness checks;
- near-kickoff invalidation;
- provider availability;
- scheduling.

## Parity test

Для фиксированного match/decision_time offline и online режимы должны дать одинаковую вероятность в допустимой точности.
