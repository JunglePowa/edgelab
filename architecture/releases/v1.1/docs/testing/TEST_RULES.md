# Test Rules

- bug fix начинается с regression test;
- test names описывают поведение;
- time фиксируется;
- random seed фиксируется;
- external calls mock/fake;
- DB test создаёт минимальные данные;
- snapshots применяются только для стабильных контрактов.

Критическая логика должна иметь boundary и failure tests.
