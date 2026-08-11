# Engineering Workflow

## 1. Intake

Перед реализацией агент обязан определить:

- бизнес-цель;
- текущий этап roadmap;
- затронутые bounded contexts;
- связанные ADR;
- риски;
- критерии приёмки.

## 2. Design

Перед кодом создать краткий design note:

- scope;
- sequence;
- data changes;
- API changes;
- migration impact;
- testing plan;
- rollback plan.

## 3. Implementation

Реализовывать минимальный законченный инкремент.

Запрещено:

- смешивать несколько крупных задач;
- переписывать соседние модули без необходимости;
- менять архитектуру молча;
- оставлять критические TODO.

## 4. Verification

Обязательные проверки:

```bash
ruff check .
ruff format --check .
mypy .
pytest
python manage.py check
python manage.py makemigrations --check --dry-run
```

## 5. Review

Проверить:

- архитектуру;
- корректность;
- тесты;
- безопасность;
- observability;
- performance;
- документацию;
- rollback.

## 6. Delivery

В итоговом отчёте указать:

- что изменено;
- какие файлы;
- какие тесты запущены;
- результаты;
- ограничения;
- следующие шаги.
