# Provider Contracts

## Base Adapter

```python
class ProviderAdapter(Protocol):
    provider_code: str

    def healthcheck(self) -> ProviderHealth: ...
    def fetch(self, request: ProviderRequest) -> RawProviderResponse: ...
    def parse(self, raw: RawPayloadRef) -> list[ProviderDTO]: ...
```

## Historical File Adapter

```python
class HistoricalFileProvider(Protocol):
    def discover_files(self, competition, season): ...
    def download_file(self, file_ref): ...
    def parse_matches(self, raw_file): ...
    def parse_odds(self, raw_file): ...
```

## Fixture API Adapter

```python
class FixtureProvider(Protocol):
    def fetch_competitions(self): ...
    def fetch_fixtures(self, date_from, date_to): ...
    def fetch_results(self, date_from, date_to): ...
```

## Team Rating Adapter

```python
class TeamRatingProvider(Protocol):
    def fetch_ratings(self, rating_date): ...
```

## Required response metadata

- provider_code;
- request_id;
- requested_at;
- received_at;
- source_reference;
- status_code;
- content_type;
- checksum;
- parser_version.

## Error taxonomy

- TemporaryProviderError;
- RateLimitError;
- AuthenticationError;
- UnsupportedResourceError;
- InvalidPayloadError;
- SchemaDriftError;
- MappingError;
- PermanentProviderError.

Retries only for temporary and rate-limit errors.
