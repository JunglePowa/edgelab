# Bankroll Ledger

Ledger является source of truth.

Типы операций:

- INITIAL_DEPOSIT;
- STAKE_RESERVED;
- STAKE_RELEASED;
- BET_SETTLED_WIN;
- BET_SETTLED_LOSS;
- BET_VOIDED;
- CORRECTION;
- TRANSFER.

Операции immutable. Баланс вычисляется из проводок. Коррекция создаёт новую транзакцию.
