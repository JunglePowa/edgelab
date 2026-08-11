# Data Lineage

## Цепочка

```text
RawPayload
→ ImportBatch
→ ImportItem
→ Normalized Entity
→ FeatureValue
→ FeatureSnapshot
→ Prediction
→ StrategyEvaluation
→ RiskDecision
→ Signal
→ VirtualBet
→ Settlement
```

## Обязательные ссылки

Normalized record: provider, raw payload, import item, mapping version.

Feature value: feature version, source records, calculation run и decision time.

Prediction: model version, feature snapshot и artifact checksum.

Signal: prediction, strategy version, risk policy и odds snapshot.

Backtest: dataset version, version ids, code commit и configuration hash.

## Audit questions

- Почему создан signal?
- Какие данные использованы?
- Какие данные исключены как будущие?
- Какая строка CSV дала коэффициент?
- Какая версия feature formula применялась?
- Можно ли повторить backtest?
