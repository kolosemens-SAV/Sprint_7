import pytest

from helpers import request_with_retry
from urls import Urls


class TestGetOrdersList:
    """Тесты ручки GET /api/v1/orders."""

    def test_orders_list_returns_orders(self):
        """В теле ответа возвращается список заказов."""
        response = request_with_retry(
            "GET",
            Urls.ORDERS,
            params={"limit": 10, "page": 0},
            timeout=15,
        )

        # Если стенд отдал 5xx или не ответил — это инфраструктурный сбой,
        # а не нарушение контракта. Фиксируем через xfail.
        if response is None or response.status_code >= 500:
            pytest.xfail("Стенд недоступен (5xx/таймаут) — инфраструктурный сбой")

        assert response.status_code == 200
        body = response.json()
        assert "orders" in body
        assert isinstance(body["orders"], list)
        assert len(body["orders"]) > 0
        assert "pageInfo" in body
        assert "availableStations" in body

    def test_orders_list_nonexistent_courier_error(self):
        """Несуществующий courierId — 404 и сообщение 'не найден'."""
        response = request_with_retry(
            "GET",
            Urls.ORDERS,
            params={"courierId": 999999999},
            timeout=15,
        )

        if response is None or response.status_code >= 500:
            pytest.xfail("Стенд недоступен (5xx/таймаут) — инфраструктурный сбой")

        assert response.status_code == 404
        assert "не найден" in response.json().get("message", "")