# Python Coding Standard

## Общие правила

- Python 3.12+;
- type hints обязательны;
- `from __future__ import annotations`;
- dataclasses или typed DTO для контрактов;
- `Decimal` для денег и коэффициентов;
- timezone-aware datetime;
- pathlib для файлов;
- enum для ограниченных наборов значений.

## Функции

- одна ответственность;
- предпочтительно до 40–60 строк;
- явные входы и выходы;
- без скрытого глобального состояния;
- без mutable default arguments.

## Исключения

- доменные ошибки имеют собственные типы;
- не использовать bare `except`;
- не скрывать исключение без логирования;
- external errors преобразуются в внутреннюю taxonomy.

## Запрещено

- `eval`;
- небезопасная десериализация;
- float для денег;
- shell command concatenation;
- глобальные singleton-состояния без причины.
