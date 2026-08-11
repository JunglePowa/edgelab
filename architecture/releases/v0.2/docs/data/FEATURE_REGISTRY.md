# Feature Registry

## FeatureDefinition

Поля: code, name, description, data type, entity scope, owner context, status.

## FeatureVersion

Поля: formula/algorithm reference, dependencies, window, missing policy, temporal policy, implementation checksum, created_at.

Статусы: DRAFT, ACTIVE, DEPRECATED, BLOCKED, EXPERIMENTAL.

## Примеры

### rolling_total_goals_last_5
Последние пять завершённых матчей до decision time.

### elo_difference
Последние доступные рейтинги хозяев и гостей до decision time.

### market_probability_over_2_5
Нормализация вероятностей Over и Under с удалением маржи.

## Missing values

Причины: NOT_AVAILABLE, NOT_APPLICABLE, PROVIDER_MISSING, INSUFFICIENT_HISTORY, INVALID_SOURCE.

Нельзя заменять missing на 0 без отдельной версии правила.

## FeatureSetVersion

Неизменяемый набор FeatureVersion.
