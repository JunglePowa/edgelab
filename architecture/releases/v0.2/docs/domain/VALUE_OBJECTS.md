# Value Objects

- Odds: Decimal, value > 1.
- Probability: Decimal in [0,1].
- Money: amount, currency/unit, rounding policy.
- Stake: Money с ограничениями банка и exposure.
- Edge: model probability minus market probability.
- ExpectedReturn: `p * odds - 1`.
- ImpliedProbability: probability from odds.
- MarginAdjustedProbability: de-vig market probability.
- DecisionTime: момент или policy принятия решения.
- TimeWindow: интервал относительно kickoff.
- MatchScore: home_goals, away_goals.
- TotalLine: например 2.5.
- MarketKey: market type, line, period.
- SelectionKey: канонический исход.
- ProviderCode и ExternalEntityId.
- Checksum и ConfigurationHash.
- DataQualityScore и Confidence.
- ROI, Yield, Drawdown и CLV с явно зафиксированной формулой.
- FeatureValue: typed value, missing reason, provenance.

Float запрещён для денег, коэффициентов и вероятностей.
