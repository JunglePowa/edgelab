# Migration Rules

## Общие правила

- миграции маленькие;
- schema и data migrations разделяются;
- backfill идёт отдельным шагом;
- большие операции chunked;
- nullable-first для новых обязательных полей;
- index creation оценивается по блокировкам.

## Запрещено

- удаление данных без retention decision;
- необратимая миграция без предупреждения;
- долгий Python loop по всей таблице;
- rename через drop/create без необходимости.

## Deployment sequence

1. backward-compatible schema;
2. deploy code supporting both states;
3. backfill;
4. validate;
5. enforce constraint;
6. remove legacy later.
