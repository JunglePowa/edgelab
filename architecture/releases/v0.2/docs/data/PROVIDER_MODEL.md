# Provider Model

## DataProvider

Code, name, provider type, status, terms_reviewed_at, attribution и rate limit policy.

## ProviderEntityMapping

Provider, entity type, external id, internal entity id, confidence, mapping method, valid_from, valid_to и reviewer.

Mapping methods:
- EXACT_EXTERNAL_ID;
- EXACT_ALIAS;
- DETERMINISTIC;
- FUZZY_REVIEWED;
- MANUAL;
- REJECTED.

## Match identity

1. Existing provider mapping.
2. Competition mapping.
3. Team mappings.
4. Kickoff tolerance.
5. Manual review.

## ImportBatch

Provider, source reference, checksum, started_at, finished_at, status, parser version, mapping version и counters.

## RawPayload

Provider, storage reference, checksum, content type, received_at, request metadata и retention class.

## Conflict policy

Провайдеры не перезаписывают друг друга. Для значения сохраняются source, observed_at, quality и canonical selection policy.
