# Feature Registry Lifecycle

## Objects

- FeatureDefinition: stable semantic identity.
- FeatureVersion: immutable implementation.
- FeatureSetVersion: immutable collection.

## Statuses

DRAFT, REVIEW, ACTIVE, EXPERIMENTAL, DEPRECATED, BLOCKED, RETIRED.

## Promotion criteria

- formula documented;
- temporal policy documented;
- missing policy documented;
- tests defined;
- lineage complete;
- leakage review passed;
- reproducibility passed.

Dependency cycles are forbidden.
