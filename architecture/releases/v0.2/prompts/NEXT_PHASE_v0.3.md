# EdgeLab v0.3 Prompt — Physical Data Model & Data Dictionary

Изучи v0.1, v0.1.1 и v0.2.

Подготовь v0.3 без application code.

Обязательные результаты:
1. PostgreSQL-oriented physical schema;
2. полный Data Dictionary;
3. типы полей и nullability;
4. unique/check constraints;
5. indexes;
6. partitioning candidates;
7. retention policy;
8. audit fields;
9. Django model mapping blueprint;
10. migration order;
11. seed/reference data;
12. enum catalogue;
13. naming conventions;
14. delete/archive policy;
15. query patterns;
16. performance risks;
17. updated ER PlantUML;
18. минимум пять ADR.

Особое внимание: OddsSnapshot volume, FeatureValue storage, immutable versions, ledger consistency, provider mappings, match deduplication, decision-time queries и backtest reproducibility.

Не создавай actual Django models или migrations. Не переходи к v0.4.
