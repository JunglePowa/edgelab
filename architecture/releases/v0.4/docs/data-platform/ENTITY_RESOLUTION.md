# Entity Resolution

## Competition resolution

Priority:

1. provider mapping;
2. explicit configuration;
3. exact normalized name;
4. manual review.

## Team resolution

Priority:

1. provider external mapping;
2. exact TeamAlias;
3. exact normalized name;
4. deterministic alias rules;
5. fuzzy candidate;
6. manual review.

## Normalization examples

- trim;
- Unicode normalization;
- case folding;
- punctuation normalization;
- common suffix handling only through versioned rules.

## Confidence levels

- 1.00 direct external mapping;
- 0.95 exact alias;
- 0.85 deterministic rule;
- below threshold manual review.

## Forbidden

- automatic merge on low-confidence fuzzy match;
- deletion of mapping history;
- reuse of external id for another internal entity without audit.

## Merge

Team merge creates:

- canonical team;
- merged-from reference;
- mapping migration;
- audit event.
