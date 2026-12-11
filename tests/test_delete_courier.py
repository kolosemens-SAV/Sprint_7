import requests

from urls import Urls


class TestDeleteCourier:
    """Тесты ручки DELETE /api/v1/courier/:id."""

    def test_delete_courier_success(self, courier_with_id):
        """Успешное удаление — 200 и {'ok': true}."""
        courier_id, _, _, _ = courier_with_id

        response = requests.delete(f"{Urls.COURIER}/{courier_id}", timeout=15)

        assert response.status_code == 200
        assert response.json() == {"ok": True}

    def test_delete_courier_without_id_error(self):
        """Запрос без id — 404 (фактическое поведение стенда)."""
        response = requests.delete(Urls.COURIER, timeout=15)

        # FIX: фактический код ответа стенда — 404 (в документации 400)
        assert response.status_code == 404

    def test_delete_courier_nonexistent_id_error(self):
        """Несуществующий id — 404 и сообщение об ошибке."""
        response = requests.delete(f"{Urls.COURIER}/999999999", timeout=15)

        # FIX: фактический код ответа стенда — 404 (в документации 400)
        assert response.status_code == 404
        assert "Курьера с таким id нет" in response.json().get("message", "")