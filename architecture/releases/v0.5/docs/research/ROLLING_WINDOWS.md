# Rolling Windows

## Types

- last N completed matches;
- last N home matches;
- last N away matches;
- trailing calendar days;
- season-to-date;
- exponentially weighted.

## Eligibility

A match is included only when final and available before decision time.

## Leakage protection

Never use the current match, future matches, future tables or full-season aggregates unavailable at decision time.
