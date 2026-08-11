# EdgeLab v0.4 Prompt — Data Platform

Изучи архитектурные релизы v0.1–v0.3.

Подготовь v0.4 Data Platform specification без полноценного application implementation.

Обязательные артефакты:

1. provider adapter contracts;
2. Football-Data.co.uk downloader/parser specification;
3. football-data.org synchronization specification;
4. ClubElo import specification;
5. RAW storage design;
6. staging and normalization pipeline;
7. declarative column mapping;
8. team alias/entity resolution workflow;
9. match deduplication algorithm;
10. import batch state machine;
11. retry and rate-limit policies;
12. data-quality rules;
13. reconciliation reports;
14. Celery queue/task map;
15. management command contracts;
16. observability and runbooks;
17. test datasets and acceptance scenarios;
18. sequence and activity diagrams;
19. OpenAPI/CLI import interfaces where relevant;
20. ADR updates.

Baseline must run only on free sources. Understat and FBref remain non-critical experimental/manual sources.

Do not переходить к Research Platform или писать весь Django-проект.
