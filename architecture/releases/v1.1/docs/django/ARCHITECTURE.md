# Django Architecture

## Слои

```text
API / Admin / Tasks
→ Application Services
→ Domain Services
→ Repositories / Selectors
→ Django Models
```

## Models

Models содержат:

- структуру;
- constraints;
- минимальные invariants;
- простые domain helpers.

Не содержат:

- сложные use cases;
- внешние API calls;
- orchestration;
- Telegram logic.

## Services

Services:

- реализуют use case;
- управляют transaction boundary;
- вызывают repositories;
- публикуют domain events.

## Selectors

Selectors отвечают за чтение и оптимизированные querysets.

## Tasks

Celery task является тонкой оболочкой над service.
