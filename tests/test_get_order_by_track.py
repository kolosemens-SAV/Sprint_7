import allure

from data import ErrorMessages, NotFoundIds
from api_client import get_order_by_track, get_order_by_track_raw


@allure.feature("Получение заказа по треку")
class TestGetOrderByTrack:

    @allure.title("Заказ по треку возвращается")
    def test_get_order_by_track_success(self, created_order):
        response = get_order_by_track(created_order)
        assert response.status_code == 200
        body = response.json()
        assert "order" in body
        assert isinstance(body["order"], dict)
        assert body["order"]["track"] == created_order

    @allure.title("Без трека — ошибка")
    def test_get_order_without_track_error(self):
        response = get_order_by_track_raw()
        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.ORDER_NOT_ENOUGH_DATA_SEARCH

    @allure.title("Несуществующий трек — ошибка")
    def test_get_order_nonexistent_track_error(self):
        response = get_order_by_track(NotFoundIds.TRACK)
        assert response.status_code == 404
        assert response.json()["code"] == 404
        assert response.json()["message"] == ErrorMessages.ORDER_TRACK_NOT_FOUND