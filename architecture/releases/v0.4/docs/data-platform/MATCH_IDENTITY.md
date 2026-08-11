# Match Identity

## Business identity

Candidate key:

- competition season;
- home team;
- away team;
- scheduled kickoff with tolerance.

## Primary identity

Internal UUID.

## Rules

- provider ID is mapping, not PK;
- postponed match remains same match when identity is clear;
- abandoned replay may be new match depending on competition rules;
- duplicate candidates go to reconciliation.

## Match fingerprint

A versioned deterministic fingerprint may use:

```text
competition_season_id
+ home_team_id
+ away_team_id
+ normalized scheduled date
```

Fingerprint is helper, not absolute truth.

## Reconciliation outcomes

- SAME_MATCH;
- NEW_MATCH;
- REPLAY;
- DUPLICATE;
- MANUAL_REVIEW.
