# ClubElo Import

## Scope

- club rating;
- rating date;
- club name;
- country/competition metadata when available.

## Rules

- snapshot immutable;
- mapping to internal team required;
- latest available before decision time;
- unknown club goes to review;
- rating date and received_at both stored.

## Fallback

If ClubElo missing:

1. internal Elo;
2. previous valid rating within configured age;
3. missing feature.

Silent substitution is forbidden.
