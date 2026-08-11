# Seed and Reference Data

## Seeded records

- provider codes: FOOTBALL_DATA_UK, FOOTBALL_DATA_ORG, CLUB_ELO, OPEN_METEO, NOMINATIM;
- market codes: TOTAL_GOALS_FT, MATCH_RESULT_FT, BTTS_FT;
- selections: OVER_2_5, UNDER_2_5, HOME, DRAW, AWAY, YES, NO;
- initial competitions supported by importer;
- configuration schemas for strategy DSL.

## Rules

- use stable codes, never translated labels as keys;
- seed is idempotent;
- deleting a seeded market used by facts is prohibited;
- additions use a new migration or versioned bootstrap command;
- environment-specific secrets are never seed data.
