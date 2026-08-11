# Canonicalization

## Principle

Canonical data is a selected view over provider facts.

Provider facts are never overwritten by another provider.

## Selection criteria

- provider priority;
- observed time;
- mapping confidence;
- validation status;
- freshness;
- manual override.

## Manual override

Must include:

- actor;
- reason;
- timestamp;
- previous value;
- new value;
- evidence.

## Result conflict

If providers disagree on final score:

- block settlement;
- create conflict;
- require reconciliation;
- do not choose silently.

## Kickoff conflict

Maintain history and current selected kickoff.
