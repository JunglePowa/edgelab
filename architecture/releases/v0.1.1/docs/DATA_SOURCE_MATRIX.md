# Free Data Source Matrix

| Источник | Назначение | Автоматизация | Роль |
|---|---|---:|---|
| Football-Data.co.uk | История матчей и коэффициентов | Высокая | Primary historical provider |
| football-data.org Free | Fixtures, статусы, результаты | Высокая | Current sync |
| ClubElo | Рейтинг силы клубов | Высокая | Feature provider |
| Open-Meteo | Погода | Высокая | Optional experiment |
| OSM/Nominatim | Координаты | Средняя | Cached enrichment |
| Understat | xG и shots | Средняя | Experimental |
| FBref | Расширенная статистика | Низкая для production | Manual research only |

## Основные выводы

- Football-Data.co.uk является ядром исторического бэктеста.
- football-data.org дополняет систему актуальными fixtures и результатами.
- ClubElo даёт независимый baseline силы команд.
- Closing odds нельзя использовать для решения, принятого раньше закрытия линии.
- Optional provider не должен блокировать prediction pipeline.
- Доменная модель не содержит названий колонок конкретного источника.
