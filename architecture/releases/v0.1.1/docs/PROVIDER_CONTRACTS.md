# Provider Contracts

Каждый adapter обязан:

- возвращать внутренние DTO;
- не содержать бизнес-логику;
- иметь timeout;
- классифицировать ошибки;
- соблюдать rate limit;
- поддерживать idempotency;
- сохранять provenance.

## Metadata

- provider_code;
- provider_version;
- request_id;
- requested_at;
- received_at;
- source_reference;
- payload_checksum;
- parser_version.

## Ошибки

- TemporaryProviderError;
- RateLimitError;
- AuthenticationError;
- InvalidPayloadError;
- MappingError;
- UnsupportedCompetitionError;
- PermanentProviderError.

Retries разрешены только для временных ошибок.
