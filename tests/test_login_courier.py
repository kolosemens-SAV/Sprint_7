import allure
import pytest

from data import CourierData, ErrorMessages
from api_client import login_courier, login_courier_raw


@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    def test_login_success_returns_id(self, courier):
        response = login_courier(courier["login"], courier["password"])
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Нельзя залогиниться без поля login")
    def test_login_missing_login_error(self, courier):
        payload = {"password": courier["password"]}
        response = login_courier_raw(payload)
        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.COURIER_NOT_ENOUGH_DATA_LOGIN

    @allure.title("Нельзя залогиниться без поля password")
    @pytest.mark.skip(reason="Дефект стенда: login без password возвращает 504 Service unavailable")
    def test_login_missing_password_error(self, courier):
        payload = {"login": courier["login"]}
        response = login_courier_raw(payload)
        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.COURIER_NOT_ENOUGH_DATA_LOGIN

    @allure.title("Неверный пароль — ошибка")
    def test_login_wrong_password_error(self, courier):
        response = login_courier(courier["login"], CourierData.WRONG_PASSWORD)
        assert response.status_code == 404
        assert response.json()["message"] == ErrorMessages.COURIER_NOT_FOUND

    @allure.title("Несуществующий пользователь — ошибка")
    def test_login_nonexistent_user_error(self):
        response = login_courier(CourierData.NONEXISTENT_LOGIN, CourierData.ANY_PASSWORD)
        assert response.status_code == 404
        assert response.json()["message"] == ErrorMessages.COURIER_NOT_FOUND