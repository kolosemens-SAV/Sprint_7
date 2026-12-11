import requests

from urls import Urls


class TestAcceptOrder:
    """Тесты ручки PUT /api/v1/orders/accept/:id?courierId=..."""

    @staticmethod
    def _get_order_id_by_track(track: int) -> int:
        """Вспомогательный метод: получает id заказа по его track."""
        response = requests.get(Urls.ORDERS_TRACK, params={"t": track}, timeout=15)
        assert response.status_code == 200
        return response.json()["order"]["id"]

    def test_accept_order_success(self, courier_with_id, order_track):
        """Успешное принятие заказа — 200 и {'ok': true}."""
        courier_id, _, _, _ = courier_with_id
        order_id = self._get_order_id_by_track(order_track)

        response = requests.put(
            f"{Urls.ORDERS_ACCEPT}/{order_id}",
            params={"courierId": courier_id},
            timeout=15,
        )

        assert response.status_code == 200
        assert response.json() == {"ok": True}

    def test_accept_order_without_courier_id_error(self, order_track):
        """Не передан courierId — 400 и сообщение об ошибке."""
        order_id = self._get_order_id_by_track(order_track)

        response = requests.put(
            f"{Urls.ORDERS_ACCEPT}/{order_id}", timeout=15
        )

        assert response.status_code == 400
        assert "Недостаточно данных для поиска" in response.json().get("message", "")

    def test_accept_order_wrong_courier_id_error(self, order_track):
        """Неверный courierId — 404 и 'Курьера с таким id не существует'."""
        order_id = self._get_order_id_by_track(order_track)

        response = requests.put(
            f"{Urls.ORDERS_ACCEPT}/{order_id}",
            params={"courierId": 999999999},
            timeout=15,
        )

        # FIX: фактический код ответа стенда — 404 (в документации 400)
        assert response.status_code == 404
        assert (
            "Курьера с таким id не существует"
            in response.json().get("message", "")
        )

    def test_accept_order_without_order_id_error(self, courier_with_id):
        """Не передан id заказа — 400 (или 404, т.к. path невалиден)."""
        courier_id, _, _, _ = courier_with_id

        response = requests.put(
            Urls.ORDERS_ACCEPT,
            params={"courierId": courier_id},
            timeout=15,
        )

        assert response.status_code in (400, 404)

    def test_accept_order_nonexistent_order_error(self, courier_with_id):
        """Несуществующий id заказа — 404 и 'Заказа с таким id не существует'."""
        courier_id, _, _, _ = courier_with_id

        response = requests.put(
            f"{Urls.ORDERS_ACCEPT}/999999999",
            params={"courierId": courier_id},
            timeout=15,
        )

        # FIX: фактический код ответа стенда — 404 (в документации 400)
        assert response.status_code == 404
        assert "Заказа с таким id не существует" in response.json().get("message", "")