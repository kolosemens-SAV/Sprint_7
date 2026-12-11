# Фактический контракт API (по результатам прогона)

Расхождения между документацией и реальным поведением стенда
`https://qa-scooter.praktikum-services.ru`.

## Коды ответов

| Ручка | Условие | Документация | Факт | Тест |
|---|---|---|---|---|
| POST /api/v1/courier | дубликат логина | 400 | 409 | `test_create_courier_duplicate_login_error` |
| POST /api/v1/courier/login | неверная пара | 400 | 404 | `test_login_wrong_password_error` |
| POST /api/v1/courier/login | несуществующий логин | 400 | 404 | `test_login_nonexistent_user_error` |
| DELETE /api/v1/courier/:id | без id | 400 | 404 | `test_delete_courier_without_id_error` |
| DELETE /api/v1/courier/:id | несуществующий id | 400 | 404 | `test_delete_courier_nonexistent_id_error` |
| PUT /api/v1/orders/accept/:id | неверный courierId | 400 | 404 | `test_accept_order_wrong_courier_id_error` |
| PUT /api/v1/orders/accept/:id | несуществующий orderId | 400 | 404 | `test_accept_order_nonexistent_order_error` |
| GET /api/v1/orders/track | несуществующий t | 400 | 404 | `test_get_order_nonexistent_track_error` |

## Дефект стенда: POST /api/v1/courier/login без поля password

**Симптом:** запрос без `password` не возвращает ответ в течение 15 с
(`requests.exceptions.ReadTimeout`). Иногда вместо таймаута приходит
`504 Gateway Timeout`.

**Ожидаемое поведение (по документации):** `400 Bad Request`
`{"message": "Недостаточно данных для входа"}`.

**Воспроизведение:**
```bash
curl -X POST https://qa-scooter.praktikum-services.ru/api/v1/courier/login \
     -d "login=some_login"
# → зависание / 504 / ReadTimeout
## Итоги тестирования

| Показатель | Значение |
|---|---|
| Всего тестов | 26 |
| Passed | 24 |
| Xfailed | 2 (известные дефекты стенда) |
| Failed | 0 |
| Error | 0 |

### Известные дефекты стенда (xfail)

1. `POST /api/v1/courier/login` без поля `password` — не отвечает
   (504 / ReadTimeout). Ожидается 400.
2. `GET /api/v1/orders` периодически отдаёт 502/504 — перегрузка
   бэкенда учебного стенда.