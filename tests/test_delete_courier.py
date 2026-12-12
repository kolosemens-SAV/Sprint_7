import allure

from data import ErrorMessages, NotFoundIds
from api_client import delete_courier, delete_courier_without_id


@allure.feature("Удаление курьера")
class TestDeleteCourier:

    @allure.title("Курьера можно удалить")
    def test_delete_courier_success(self, courier_id):
        response = delete_courier(courier_id)
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Удаление без id — ошибка")
    def test_delete_courier_without_id_error(self):
        response = delete_courier_without_id()
        assert response.status_code == 404
        assert response.json()["code"] == 404
        assert response.json()["message"] == ErrorMessages.NOT_FOUND

    @allure.title("Удаление несуществующего курьера — ошибка")
    def test_delete_courier_nonexistent_id_error(self):
        response = delete_courier(NotFoundIds.COURIER_ID)
        assert response.status_code == 404
        assert response.json()["code"] == 404
        assert response.json()["message"] == ErrorMessages.COURIER_ID_NOT_FOUND