# Prompt for EdgeLab v0.2

Изучи весь комплект EdgeLab v0.1.

Подготовь архитектурный релиз v0.2: Domain & Data Model.

Не создавай Django-проект и production-код.

Обязательные результаты:

1. bounded contexts;
2. список aggregates, entities, value objects;
3. ownership данных между модулями;
4. полная ER-модель;
5. temporal model для odds, statistics, features и predictions;
6. модель provider mappings;
7. модель ImportBatch и ImportError;
8. Experiment Registry;
9. Strategy и StrategyVersion;
10. BacktestRun immutable configuration;
11. Bankroll ledger;
12. правила idempotency и uniqueness;
13. retention policy;
14. PlantUML ER diagram;
15. sequence diagram исторического импорта;
16. минимум пять новых ADR;
17. список открытых вопросов.

Требования:

- Decimal для коэффициентов и денег;
- timezone-aware datetime;
- никаких будущих данных;
- внешние ID не являются внутренними primary key;
- версии, использованные в эксперименте, неизменяемы;
- ручное изменение исторического результата должно попадать в audit log;
- модель должна поддерживать несколько поставщиков;
- модель должна расширяться на рынки Under, BTTS и 1X2.

В конце выдай:

- список документов;
- основные решения;
- спорные места;
- риски;
- критерии готовности к v0.3.

Не переходи к v0.3.
