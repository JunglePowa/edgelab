# RAW → NORMALIZED Pipeline

## 1. Fetch

Результат Fetch:

- request metadata;
- response metadata;
- received_at;
- content type;
- payload bytes;
- checksum;
- provider request id.

## 2. RAW persistence

RAW immutable.

Повторный одинаковый payload определяется checksum.

Новая загрузка того же URL с другим содержимым создаёт новый RawPayload.

## 3. Structural validation

Проверяется:

- content type;
- encoding;
- обязательные колонки;
- допустимые типы;
- размер;
- наличие строк;
- дубликаты заголовков.

## 4. Parsing

Parser создаёт provider DTO.

Provider DTO не является доменной моделью.

## 5. Semantic validation

Проверяется:

- home != away;
- goals non-negative;
- odds > 1;
- kickoff parseable;
- competition supported;
- season resolvable.

## 6. Entity resolution

- direct provider mapping;
- exact alias;
- deterministic matching;
- fuzzy candidate;
- manual review.

## 7. Normalize

Создаются/обновляются:

- competitions;
- seasons;
- teams;
- matches;
- results;
- odds snapshots;
- ratings.

## 8. Canonicalize

Каноническое значение выбирается policy.

Источник не перезаписывается и не теряется.

## 9. Publish

После успешной нормализации создаётся внутреннее событие.

## 10. Quality checks

Pipeline завершает batch статусом:

- SUCCESS;
- PARTIAL;
- FAILED;
- QUARANTINED.
