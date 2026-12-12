import allure
import pytest

from data import ErrorMessages
from helpers import generate_courier_payload
from api_client import create_courier


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, created_courier):
        response = create_courier(created_courier)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_courier_duplicate_login_error(self, created_courier):
        create_courier(created_courier)
        second = create_courier(created_courier)
        assert second.status_code == 409
        assert second.json()["message"] == ErrorMessages.COURIER_LOGIN_ALREADY_EXISTS

    @allure.title("Нельзя создать курьера без поля {missing_field}")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_field_error(self, missing_field):
        payload = generate_courier_payload()
        payload.pop(missing_field)
        response = create_courier(payload)
        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.COURIER_NOT_ENOUGH_DATA_CREATE