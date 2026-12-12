import allure

from data import ErrorMessages, NotFoundIds
from helpers import get_orders


@allure.feature("Список заказов")
class TestGetOrdersList:

    @allure.title("Список заказов возвращается")
    def test_orders_list_returns_orders(self):
        response = get_orders(limit=10, page=0)
        assert response.status_code == 200
        body = response.json()
        assert "orders" in body
        assert isinstance(body["orders"], list)
        assert "pageInfo" in body
        assert "availableStations" in body

    @allure.title("Несуществующий courierId — ошибка")
    def test_orders_list_nonexistent_courier_error(self):
        response = get_orders(courier_id=NotFoundIds.COURIER_ID)
        assert response.status_code == 404
        assert response.json()["code"] == 404
        assert response.json()["message"] == ErrorMessages.courier_with_id_not_found(
            NotFoundIds.COURIER_ID
        )