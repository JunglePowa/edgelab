# Temporal Safety Checklist

- [ ] Все observations имеют timestamp.
- [ ] Используются только данные до decision time.
- [ ] Текущий матч исключён из rolling window.
- [ ] Future-fitted aggregates отсутствуют.
- [ ] Closing odds не используются раньше close.
- [ ] Train preprocessing не fit на test.
- [ ] Test set не используется для tuning.
