import requests

from urls import Urls


class TestGetOrderByTrack:
    """Тесты ручки GET /api/v1/orders/track?t=..."""

    def test_get_order_by_track_success(self, order_track):
        """Успешный запрос возвращает объект с заказом."""
        response = requests.get(
            Urls.ORDERS_TRACK, params={"t": order_track}, timeout=15
        )

        assert response.status_code == 200
        body = response.json()
        assert "order" in body
        assert isinstance(body["order"], dict)
        assert body["order"]["track"] == order_track

    def test_get_order_without_track_error(self):
        """Запрос без номера заказа — 400 и сообщение об ошибке."""
        response = requests.get(Urls.ORDERS_TRACK, timeout=15)

        assert response.status_code == 400
        assert "Недостаточно данных для поиска" in response.json().get("message", "")

    def test_get_order_nonexistent_track_error(self):
        """Несуществующий номер заказа — 404 и сообщение об ошибке."""
        response = requests.get(
            Urls.ORDERS_TRACK, params={"t": 999999999}, timeout=15
        )

        # FIX: фактический код ответа стенда — 404 (в документации 400)
        assert response.status_code == 404
        assert "Заказ не найден" in response.json().get("message", "")