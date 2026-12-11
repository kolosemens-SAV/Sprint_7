import pytest
import requests

from urls import Urls


class TestCreateOrder:
    """Тесты ручки POST /api/v1/orders."""

    base_payload = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2025-01-01",
        "comment": "Saske, come back to Konoha",
    }

    @pytest.mark.parametrize(
        "color",
        [
            pytest.param(["BLACK"], id="only_black"),
            pytest.param(["GREY"], id="only_grey"),
            pytest.param(["BLACK", "GREY"], id="both_colors"),
            pytest.param([], id="no_color"),
        ],
    )
    def test_create_order_with_colors(self, color):
        """Заказ создаётся с любым набором цветов, в ответе есть track."""
        payload = {**self.base_payload, "color": color}

        response = requests.post(Urls.ORDERS, json=payload, timeout=15)

        assert response.status_code == 201
        body = response.json()
        assert "track" in body
        assert isinstance(body["track"], int)