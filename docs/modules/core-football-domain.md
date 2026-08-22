# Core Football Domain

## Purpose

Phase 01 implements the normalized football reference and match identity foundation.

## Boundaries

Implemented bounded contexts:

- Competition: `Country`, `Competition`, `Season`
- Team: `Team`, `TeamAlias`
- Match: `Match`, `MatchParticipant`, `MatchResult`, `MatchStatusHistory`
- Provider: `DataProvider`, `ProviderEntityMapping`

Not implemented in this module:

- raw payloads and import batches;
- provider API clients or importers;
- odds, markets and selections;
- features, ML, prediction, strategy, risk, backtesting, paper trading and Telegram.

## Ownership

Each app owns writes to its own models. Cross-context foreign keys are used where the architecture allows them, but provider external IDs never become primary keys for domain entities.

## Public Services

- `competitions.services.create_country`
- `competitions.services.create_competition`
- `competitions.services.create_season`
- `teams.services.create_team`
- `teams.services.add_team_alias`
- `providers.services.create_data_provider`
- `providers.services.create_provider_mapping`
- `matches.services.create_match`
- `matches.services.record_match_status`
- `matches.services.set_match_result`

## Data Integrity

Key constraints:

- UUID primary keys for domain entities.
- `Season.start_date < Season.end_date`.
- `Season` label unique inside a competition.
- `Match.home_team != Match.away_team`.
- `MatchResult` is one-to-one with `Match`.
- `ProviderEntityMapping` prevents conflicting active mappings for the same provider/entity/external ID.
- TextChoices are backed by database check constraints.

## Failure Modes

- Duplicate provider mappings raise database integrity errors.
- Naive datetime inputs raise validation errors through services/model validation.
- A second final result raises validation error before write.

## Tests

Tests live in `tests/test_competitions.py`, `tests/test_teams.py`, `tests/test_matches.py`, `tests/test_providers.py`, and `tests/test_admin_registration.py`.
