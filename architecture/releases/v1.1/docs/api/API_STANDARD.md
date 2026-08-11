# API Standard

## Versioning

```text
/api/v1/
```

## Формат ошибок

Использовать RFC 7807-compatible response:

- type;
- title;
- status;
- detail;
- instance;
- code;
- correlation_id.

## Idempotency

POST для запуска операций принимает `Idempotency-Key`.

## Pagination

Cursor pagination для больших изменяемых наборов.

Page-number допустим для admin/reference data.

## Filtering

Явно разрешённый каталог фильтров.

## Security

- authentication;
- permissions;
- throttling;
- audit для чувствительных операций.
