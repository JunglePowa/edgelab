# Physical Schema

## 1. PostgreSQL schemas

Для MVP рекомендуется одна PostgreSQL database и логические schemas:

- `core` — страны, соревнования, команды, матчи;
- `providers` — источники, raw payload, imports, mappings;
- `market` — букмекеры, рынки, selections, коэффициенты;
- `research` — features, datasets, experiments, models, predictions;
- `decision` — strategies, evaluations, signals, risk;
- `simulation` — backtests, paper trading, bankroll ledger;
- `delivery` — subscriptions, notifications;
- `ops` — jobs, audit events, configuration.

В Django допустимо оставить стандартные table names с префиксами приложений. PostgreSQL schemas являются целевой архитектурой, но их применение в MVP должно быть подтверждено отдельным spike, поскольку Django migrations работают проще в `public`.

## 2. Identity

- внутренние PK: `uuid`;
- внешние identifiers: отдельные строки в `provider_entity_mapping`;
- timestamps: `timestamptz`;
- money/odds/probability: `numeric`, никогда `double precision`;
- JSON используется только для неизменяемых конфигураций и provider payload metadata, а не как замена реляционной модели.

## 3. Core tables

### country

- `id uuid PK`;
- `code varchar(3) NOT NULL UNIQUE`;
- `name varchar(128) NOT NULL`;
- `default_timezone varchar(64) NULL`;
- audit fields.

### competition

- `id uuid PK`;
- `country_id uuid NULL FK country`;
- `code varchar(64) NOT NULL UNIQUE`;
- `name varchar(160) NOT NULL`;
- `competition_type varchar(24) NOT NULL`;
- `active boolean NOT NULL DEFAULT true`.

### season

- `id uuid PK`;
- `competition_id uuid NOT NULL FK`;
- `label varchar(32) NOT NULL`;
- `start_date date NOT NULL`;
- `end_date date NOT NULL`;
- `UNIQUE(competition_id,label)`;
- `CHECK(start_date < end_date)`.

### team

- `id uuid PK`;
- `country_id uuid NULL FK`;
- `canonical_name varchar(160) NOT NULL`;
- `short_name varchar(80) NULL`;
- `founded_year smallint NULL`;
- `active boolean NOT NULL DEFAULT true`.

### team_alias

- `id uuid PK`;
- `team_id uuid NOT NULL FK`;
- `normalized_alias varchar(180) NOT NULL`;
- `display_alias varchar(180) NOT NULL`;
- `provider_id uuid NULL FK`;
- `UNIQUE(provider_id, normalized_alias)`.

### venue

- `id uuid PK`;
- `name varchar(180) NOT NULL`;
- `city varchar(128) NULL`;
- `country_id uuid NULL FK`;
- `latitude numeric(9,6) NULL`;
- `longitude numeric(9,6) NULL`;
- `CHECK(latitude BETWEEN -90 AND 90)`;
- `CHECK(longitude BETWEEN -180 AND 180)`.

### match

- `id uuid PK`;
- `competition_id uuid NOT NULL FK`;
- `season_id uuid NOT NULL FK`;
- `home_team_id uuid NOT NULL FK`;
- `away_team_id uuid NOT NULL FK`;
- `venue_id uuid NULL FK`;
- `scheduled_kickoff_at timestamptz NOT NULL`;
- `current_kickoff_at timestamptz NOT NULL`;
- `status varchar(24) NOT NULL`;
- `round_label varchar(64) NULL`;
- `neutral_venue boolean NOT NULL DEFAULT false`;
- `CHECK(home_team_id <> away_team_id)`.

Жёсткий natural UNIQUE для match не задаётся, поскольку переносы и provider conflicts делают его опасным. Дедупликация выполняется через provider mapping и match identity service. Допускается partial uniqueness для активного canonical fingerprint после v0.4 spike.

### match_result

- `match_id uuid PK FK match`;
- `home_goals smallint NOT NULL`;
- `away_goals smallint NOT NULL`;
- `settlement_status varchar(20) NOT NULL`;
- `confirmed_at timestamptz NOT NULL`;
- `CHECK(home_goals >= 0 AND away_goals >= 0)`.

### match_schedule_version

Сохраняет историю kickoff/status:

- `id uuid PK`;
- `match_id uuid NOT NULL FK`;
- `kickoff_at timestamptz NOT NULL`;
- `status varchar(24) NOT NULL`;
- `observed_at timestamptz NOT NULL`;
- `provider_id uuid NULL`;
- `UNIQUE(match_id, observed_at, provider_id)`.

## 4. Provider tables

### data_provider

- `id uuid PK`;
- `code varchar(40) NOT NULL UNIQUE`;
- `name varchar(120) NOT NULL`;
- `provider_type varchar(24) NOT NULL`;
- `status varchar(20) NOT NULL`;
- `terms_reviewed_at timestamptz NULL`;
- `attribution_text text NULL`.

### raw_payload

- `id uuid PK`;
- `provider_id uuid NOT NULL FK`;
- `storage_uri text NOT NULL`;
- `checksum char(64) NOT NULL`;
- `content_type varchar(128) NOT NULL`;
- `received_at timestamptz NOT NULL`;
- `size_bytes bigint NULL`;
- `metadata jsonb NOT NULL DEFAULT '{}'`;
- `UNIQUE(provider_id, checksum)`.

### import_batch

- `id uuid PK`;
- `provider_id uuid NOT NULL FK`;
- `raw_payload_id uuid NULL FK`;
- `source_reference text NOT NULL`;
- `parser_version varchar(64) NOT NULL`;
- `mapping_version varchar(64) NOT NULL`;
- `status varchar(20) NOT NULL`;
- counters as integers;
- timestamps;
- `configuration_hash char(64) NOT NULL`.

### import_item

- `id bigint GENERATED ALWAYS AS IDENTITY PK`;
- `import_batch_id uuid NOT NULL FK`;
- `row_number integer NULL`;
- `external_key varchar(256) NULL`;
- `status varchar(20) NOT NULL`;
- `normalized_entity_type varchar(40) NULL`;
- `normalized_entity_id uuid NULL`;
- `payload_fragment jsonb NULL`.

### import_error

- `id bigint GENERATED ALWAYS AS IDENTITY PK`;
- `import_batch_id uuid NOT NULL FK`;
- `import_item_id bigint NULL FK`;
- `error_code varchar(64) NOT NULL`;
- `message text NOT NULL`;
- `details jsonb NOT NULL DEFAULT '{}'`.

### provider_entity_mapping

- `id uuid PK`;
- `provider_id uuid NOT NULL FK`;
- `entity_type varchar(40) NOT NULL`;
- `external_id varchar(256) NOT NULL`;
- `internal_id uuid NOT NULL`;
- `mapping_method varchar(24) NOT NULL`;
- `confidence numeric(5,4) NULL`;
- validity timestamps;
- `UNIQUE(provider_id, entity_type, external_id, valid_from)`.

## 5. Market tables

### bookmaker

- `id uuid PK`;
- `code varchar(64) NOT NULL UNIQUE`;
- `name varchar(128) NOT NULL`;
- `is_aggregator boolean NOT NULL DEFAULT false`.

### market

- `id uuid PK`;
- `code varchar(64) NOT NULL UNIQUE`;
- `market_type varchar(40) NOT NULL`;
- `period varchar(24) NOT NULL`;
- `line numeric(8,3) NULL`.

### selection

- `id uuid PK`;
- `market_id uuid NOT NULL FK`;
- `code varchar(64) NOT NULL`;
- `side varchar(24) NOT NULL`;
- `UNIQUE(market_id, code)`.

### odds_snapshot

- `id bigint GENERATED ALWAYS AS IDENTITY PK`;
- `match_id uuid NOT NULL FK`;
- `provider_id uuid NOT NULL FK`;
- `bookmaker_id uuid NULL FK`;
- `selection_id uuid NOT NULL FK`;
- `odds numeric(10,4) NOT NULL`;
- `observed_at timestamptz NOT NULL`;
- `received_at timestamptz NOT NULL`;
- `recorded_at timestamptz NOT NULL DEFAULT now()`;
- `source_kind varchar(20) NOT NULL`;
- `quality_status varchar(20) NOT NULL DEFAULT 'VALID'`;
- `CHECK(odds > 1)`;
- `UNIQUE(match_id,provider_id,bookmaker_id,selection_id,observed_at,odds)`.

Closing odds не отдельная таблица. Они выбираются selector policy и при необходимости материализуются в отчёте/backtest decision.

## 6. Statistics and ratings

### team_match_statistics

- `id bigint identity PK`;
- `match_id uuid NOT NULL FK`;
- `team_id uuid NOT NULL FK`;
- `provider_id uuid NOT NULL FK`;
- `observed_at timestamptz NOT NULL`;
- typed columns for stable basic metrics;
- `extras jsonb NOT NULL DEFAULT '{}'` only for optional metrics;
- `UNIQUE(match_id,team_id,provider_id,observed_at)`.

### team_rating_snapshot

- `id bigint identity PK`;
- `team_id uuid NOT NULL FK`;
- `provider_id uuid NOT NULL FK`;
- `rating_type varchar(32) NOT NULL`;
- `rating_value numeric(12,5) NOT NULL`;
- `effective_at timestamptz NOT NULL`;
- `received_at timestamptz NOT NULL`;
- `UNIQUE(team_id,provider_id,rating_type,effective_at)`.

## 7. Research tables

Feature storage uses a hybrid model:

- registry and versions are relational;
- one snapshot row per match/decision/feature set;
- feature values stored as `jsonb` for MVP with a typed schema checksum;
- promoted frequently queried features may later receive generated/materialized columns.

### feature_definition

- `id uuid PK`;
- `code varchar(96) NOT NULL UNIQUE`;
- `data_type varchar(24) NOT NULL`;
- `scope varchar(24) NOT NULL`;
- `status varchar(20) NOT NULL`.

### feature_version

- `id uuid PK`;
- `feature_definition_id uuid NOT NULL FK`;
- `version integer NOT NULL`;
- `implementation_ref text NOT NULL`;
- `configuration jsonb NOT NULL`;
- `configuration_hash char(64) NOT NULL UNIQUE`;
- `UNIQUE(feature_definition_id,version)`.

### feature_set_version

- `id uuid PK`;
- `code varchar(96) NOT NULL`;
- `version integer NOT NULL`;
- `schema jsonb NOT NULL`;
- `schema_hash char(64) NOT NULL UNIQUE`;
- `UNIQUE(code,version)`.

### match_feature_snapshot

- `id uuid PK`;
- `match_id uuid NOT NULL FK`;
- `decision_time timestamptz NOT NULL`;
- `feature_set_version_id uuid NOT NULL FK`;
- `values jsonb NOT NULL`;
- `missing_reasons jsonb NOT NULL DEFAULT '{}'`;
- `lineage jsonb NOT NULL`;
- `build_version varchar(64) NOT NULL`;
- `values_hash char(64) NOT NULL`;
- `UNIQUE(match_id,decision_time,feature_set_version_id,build_version)`.

### dataset_version

- immutable config, provider/import references, cutoff and checksum.

### experiment / experiment_run

Completed runs are immutable and refer to all versions and code commit.

### prediction_model / model_version / prediction

Probability: `numeric(8,7)` with CHECK 0..1.

## 8. Decision tables

### strategy / strategy_version

`strategy_version.configuration jsonb` is validated against a versioned JSON Schema. `configuration_hash` is unique.

### strategy_evaluation

Stores eligibility, explanations and evaluated odds snapshot.

### risk_policy / risk_decision

Risk decision is immutable and explains approval/rejection.

### signal

Unique dedupe key:

`UNIQUE(strategy_version_id, match_id, selection_id, decision_time)`.

## 9. Backtesting and paper trading

Backtest tables are append-only after completion. Bankroll is ledger-based.

### bankroll_account

- `id uuid PK`;
- `bankroll_id uuid NOT NULL`;
- `code varchar(96) NOT NULL`;
- `currency varchar(12) NOT NULL`;
- `UNIQUE(bankroll_id,code)`.

### bankroll_transaction

- `id uuid PK`;
- `account_id uuid NOT NULL`;
- `transaction_type varchar(32) NOT NULL`;
- `amount numeric(18,4) NOT NULL`;
- `effective_at timestamptz NOT NULL`;
- `idempotency_key varchar(128) NOT NULL UNIQUE`;
- `reference_type varchar(40) NULL`;
- `reference_id uuid NULL`;
- `CHECK(amount <> 0)`.

Cached balance is allowed only as derived value with reconciliation.
