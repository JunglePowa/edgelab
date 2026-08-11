# Product Scope v0.1

## Основной пользователь

Первичный пользователь — владелец проекта и исследователь, который:

- формулирует гипотезы;
- запускает бэктесты;
- сравнивает стратегии;
- наблюдает paper trading;
- изучает качество данных и моделей.

## MVP

MVP должен позволять:

1. импортировать исторические матчи и коэффициенты;
2. хранить снимки коэффициентов с timestamp;
3. рассчитывать базовые rolling features;
4. создавать версионируемые стратегии;
5. запускать временно корректный backtest;
6. считать ROI, yield, CLV, drawdown и streaks;
7. вести paper trading;
8. просматривать результаты в Django Admin;
9. получать сигналы в Telegram.

## Первый рынок

- Football;
- pre-match;
- Total Over 2.5;
- одиночные ставки;
- европейские национальные высшие лиги.

## Вне MVP

- реальные автоматические ставки;
- live betting;
- арбитраж;
- surebets;
- пользовательские платежи;
- мобильное приложение;
- социальная сеть;
- маркетплейс прогнозистов;
- сложный AutoML;
- нейронные сети;
- десятки поставщиков данных;
- коммерческий multi-tenant SaaS.

## Функциональные контуры

### Data Platform

- providers;
- imports;
- entity matching;
- matches;
- odds;
- statistics;
- data quality.

### Research Platform

- features;
- experiments;
- models;
- strategies;
- backtests;
- reports.

### Decision Platform

- predictions;
- value;
- risk;
- signals;
- portfolio;
- paper trading.

### Delivery Platform

- Django Admin;
- REST API;
- Telegram;
- operational alerts.

## Критерий MVP

MVP готов, когда один и тот же backtest можно повторить на той же версии данных и получить идентичный набор ставок и метрик.
