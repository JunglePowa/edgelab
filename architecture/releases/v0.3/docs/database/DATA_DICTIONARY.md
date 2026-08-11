# Data Dictionary

Ниже приведён обязательный формат описания каждого поля для реализации v0.4:

| Attribute | Meaning |
|---|---|
| Table | Физическая таблица |
| Column | Имя столбца |
| PostgreSQL type | Тип |
| Nullable | Допускает NULL |
| Default | Значение по умолчанию |
| Source | Кто заполняет |
| Validation | Бизнес-правила |
| Indexed | Индекс |
| Sensitive | Чувствительность |
| Retention | Срок хранения |

## Critical dictionary

| Table.Column | Type | Null | Source | Rule |
|---|---|---:|---|---|
| match.current_kickoff_at | timestamptz | no | canonicalization | timezone-aware |
| odds_snapshot.odds | numeric(10,4) | no | provider | > 1 |
| odds_snapshot.observed_at | timestamptz | no | provider/mapping | <= received_at with tolerance |
| match_feature_snapshot.decision_time | timestamptz | no | feature job | < kickoff |
| prediction.probability | numeric(8,7) | no | model | 0..1 |
| strategy_version.configuration | jsonb | no | researcher | schema validated |
| bankroll_transaction.amount | numeric(18,4) | no | settlement/risk | non-zero |
| provider_entity_mapping.confidence | numeric(5,4) | yes | matcher | 0..1 |

## Audit fields standard

Mutable reference tables:

- `created_at timestamptz NOT NULL DEFAULT now()`;
- `updated_at timestamptz NOT NULL DEFAULT now()`;
- `created_by uuid NULL`;
- `updated_by uuid NULL`.

Immutable fact tables:

- only `created_at`/`recorded_at`;
- no silent update;
- correction creates new version and audit event.

## JSONB rules

Every JSONB configuration must have:

- schema version;
- configuration hash;
- validation at write time;
- canonical JSON serialization before hashing.

JSONB must not contain arbitrary Python objects, secrets or unserialized Decimal/datetime values.
