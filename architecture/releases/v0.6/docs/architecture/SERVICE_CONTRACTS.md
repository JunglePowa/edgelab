# Service Contracts

## PredictionService

```python
predict(match_id, decision_time, model_version_id)
```

## MarketEvaluationService

```python
evaluate_market(match_id, decision_time, market_key, odds_policy)
```

## ValueService

```python
calculate(prediction, market_evaluation)
```

## StrategyEvaluationService

```python
evaluate(strategy_version, prediction, market_evaluation, value)
```

## SignalCandidateService

```python
create_from_evaluation(strategy_evaluation)
```

Services return typed DTOs and persist through controlled repositories.
