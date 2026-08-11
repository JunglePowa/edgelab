# Missing Value Policies

## Reasons

NOT_AVAILABLE, NOT_APPLICABLE, INSUFFICIENT_HISTORY, PROVIDER_MISSING, PROVIDER_STALE, MAPPING_UNRESOLVED, TEMPORAL_BLOCKED, INVALID_SOURCE, QUALITY_BLOCKED.

## Policies

- preserve missing;
- versioned constant imputation plus indicator;
- population imputation fitted on training only;
- model-native missing where supported.

Replacing missing with zero silently is forbidden.
