# Typing

## Требования

- публичные функции полностью типизированы;
- Protocol для adapter contracts;
- TypedDict/Pydantic/dataclass для DTO;
- Generic только при реальной пользе;
- `Any` допускается только на внешней границе и локализуется.

## mypy

Новые модули не должны ухудшать текущий уровень strictness.

## Narrowing

Использовать:

- isinstance;
- assert_never;
- explicit guards.

Не полагаться на неявные None assumptions.
