import allure

from data import ErrorMessages, NotFoundIds
from api_client import accept_order, accept_order_without_order_id


@allure.feature("Принятие заказа")
class TestAcceptOrder:

    @allure.title("Заказ можно принять")
    def test_accept_order_success(self, courier_id, order_id):
        response = accept_order(order_id, courier_id)
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Принятие без courierId — ошибка")
    def test_accept_order_without_courier_id_error(self, order_id):
        response = accept_order(order_id)
        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.ORDER_NOT_ENOUGH_DATA_SEARCH

    @allure.title("Принятие с неверным courierId — ошибка")
    def test_accept_order_wrong_courier_id_error(self, order_id):
        response = accept_order(order_id, NotFoundIds.COURIER_ID)
        assert response.status_code == 404
        assert response.json()["code"] == 404
        assert response.json()["message"] == ErrorMessages.COURIER_ACCEPT_NOT_FOUND

    @allure.title("Принятие без id заказа — ошибка")
    def test_accept_order_without_order_id_error(self, courier_id):
        response = accept_order_without_order_id(courier_id)
        assert response.status_code == 404
        assert response.json()["code"] == 404
        assert response.json()["message"] == ErrorMessages.NOT_FOUND

    @allure.title("Принятие несуществующего заказа — ошибка")
    def test_accept_order_nonexistent_order_error(self, courier_id):
        response = accept_order(NotFoundIds.ORDER_ID, courier_id)
        assert response.status_code == 404
        assert response.json()["code"] == 404
        assert response.json()["message"] == ErrorMessages.ORDER_NOT_FOUND