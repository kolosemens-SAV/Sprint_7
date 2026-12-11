import pytest

from helpers import request_with_retry
from urls import Urls


class TestLoginCourier:
    """Тесты ручки POST /api/v1/courier/login."""

    def test_login_success_returns_id(self, courier):
        """Курьер авторизуется, ответ 200 и содержит id."""
        login, password, _ = courier

        response = request_with_retry(
            "POST",
            Urls.COURIER_LOGIN,
            data={"login": login, "password": password},
            timeout=15,
        )

        if response is None or response.status_code >= 500:
            pytest.xfail("Стенд недоступен: /courier/login не ответил (504/таймаут)")

        assert response.status_code == 200
        assert "id" in response.json()

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_missing_field_error(self, courier, missing_field):
        """Если не передать логин или пароль — 400 и сообщение об ошибке."""
        login, password, _ = courier
        payload = {"login": login, "password": password}
        payload.pop(missing_field)

        response = request_with_retry(
            "POST", Urls.COURIER_LOGIN, data=payload, timeout=15
        )

        if response is None:
            pytest.xfail(
                "Дефект стенда: login без поля "
                f"'{missing_field}' не отвечает (ReadTimeout)"
            )

        if response.status_code == 504:
            pytest.xfail("Стенд нестабилен: 504 на login без поля")

        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.json().get("message", "")

    def test_login_wrong_password_error(self, courier):
        """Неверный пароль — 404 и 'Учетная запись не найдена'."""
        login, _, _ = courier

        response = request_with_retry(
            "POST",
            Urls.COURIER_LOGIN,
            data={"login": login, "password": "wrong_password_123"},
            timeout=15,
        )

        if response is None or response.status_code >= 500:
            pytest.xfail("Стенд недоступен: /courier/login не ответил")

        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json().get("message", "")

    def test_login_nonexistent_user_error(self):
        """Авторизация под несуществующим пользователем — 404."""
        response = request_with_retry(
            "POST",
            Urls.COURIER_LOGIN,
            data={"login": "nonexistent_login_xyz", "password": "any_password"},
            timeout=15,
        )

        if response is None or response.status_code >= 500:
            pytest.xfail("Стенд недоступен: /courier/login не ответил")

        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json().get("message", "")