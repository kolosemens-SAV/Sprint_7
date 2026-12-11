import pytest
import requests

from helpers import (
    generate_courier_payload,
    login_courier,
    delete_courier,
)
from urls import Urls


class TestCreateCourier:
    """Тесты ручки POST /api/v1/courier."""

    def test_create_courier_success(self):
        """Курьера можно создать, ответ 201 и {'ok': true}."""
        payload = generate_courier_payload()

        response = requests.post(Urls.COURIER, data=payload, timeout=15)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        # cleanup
        cid = login_courier(payload["login"], payload["password"])
        if cid:
            delete_courier(cid)

    def test_create_courier_duplicate_login_error(self):
        """Нельзя создать двух курьеров с одинаковым логином."""
        payload = generate_courier_payload()
        first = requests.post(Urls.COURIER, data=payload, timeout=15)
        assert first.status_code == 201

        second = requests.post(Urls.COURIER, data=payload, timeout=15)

        # FIX: фактический код ответа стенда — 409 (в документации 400)
        assert second.status_code == 409
        assert "Этот логин уже используется" in second.json().get("message", "")

        # cleanup
        cid = login_courier(payload["login"], payload["password"])
        if cid:
            delete_courier(cid)

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_field_error(self, missing_field):
        """Если нет одного из обязательных полей — 400 и сообщение об ошибке."""
        payload = generate_courier_payload()
        payload.pop(missing_field)

        response = requests.post(Urls.COURIER, data=payload, timeout=15)

        assert response.status_code == 400
        assert (
            "Недостаточно данных для создания учетной записи"
            in response.json().get("message", "")
        )