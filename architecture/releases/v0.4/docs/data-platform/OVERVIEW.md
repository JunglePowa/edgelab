# Data Platform Overview

## Назначение

Data Platform превращает нестабильные внешние источники в трассируемые, нормализованные и временно корректные данные.

## Уровни

```text
External Provider
→ Fetch
→ RAW
→ Validate
→ Parse
→ Resolve Identity
→ Normalize
→ Canonicalize
→ Publish
→ Quality Checks
```

## Основные компоненты

### Provider Registry

Хранит:

- provider code;
- тип;
- status;
- terms reviewed at;
- rate limit;
- attribution;
- capabilities.

### Fetch Layer

Отвечает за:

- HTTP/file access;
- timeout;
- retries;
- rate limit;
- request metadata;
- checksums.

### RAW Store

Сохраняет:

- исходные файлы;
- JSON responses;
- headers;
- received_at;
- source reference;
- payload checksum.

### Parser Layer

Преобразует RAW в provider DTO.

### Resolution Layer

Сопоставляет:

- competition;
- season;
- team;
- match;
- bookmaker;
- market.

### Normalization Layer

Создаёт внутренние записи, независимые от provider schema.

### Canonicalization Layer

Выбирает текущее каноническое значение, не уничтожая исходные версии.

### Quality Layer

Проверяет:

- completeness;
- consistency;
- freshness;
- uniqueness;
- temporal correctness;
- mapping confidence.

## Граница ответственности

Data Platform не:

- рассчитывает prediction;
- принимает betting decision;
- строит стратегию;
- управляет bankroll.
