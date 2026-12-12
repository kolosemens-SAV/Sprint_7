import pytest


class Urls:
    BASE_URL = "https://qa-scooter.praktikum-services.ru"
    COURIER = f"{BASE_URL}/api/v1/courier"
    COURIER_LOGIN = f"{BASE_URL}/api/v1/courier/login"
    ORDERS = f"{BASE_URL}/api/v1/orders"
    ORDERS_ACCEPT = f"{BASE_URL}/api/v1/orders/accept"
    ORDERS_TRACK = f"{BASE_URL}/api/v1/orders/track"
    ORDERS_CANCEL = f"{BASE_URL}/api/v1/orders/cancel"


class CourierData:
    """Тестовые данные для курьеров (литералы из тестов)."""
    WRONG_PASSWORD = "wrong_password_123"
    NONEXISTENT_LOGIN = "nonexistent_login_xyz"
    ANY_PASSWORD = "any_password"


class NotFoundIds:
    """Несуществующие id для проверок ошибок."""
    COURIER_ID = 999999999
    ORDER_ID = 999999999
    TRACK = 999999999


class OrderData:
    """Данные для создания заказа."""
    BASE_PAYLOAD = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2025-01-01",
        "comment": "Saske, come back to Konoha",
    }

    COLORS = [
        pytest.param(["BLACK"], id="only_black"),
        pytest.param(["GREY"], id="only_grey"),
        pytest.param(["BLACK", "GREY"], id="both_colors"),
        pytest.param([], id="no_color"),
    ]


class ErrorMessages:
    """Тексты ответов сервера (подтверждены curl'ом)."""
    # Курьер
    COURIER_NOT_FOUND = "Учетная запись не найдена"
    COURIER_ID_NOT_FOUND = "Курьера с таким id нет."
    COURIER_LOGIN_ALREADY_EXISTS = "Этот логин уже используется. Попробуйте другой."
    COURIER_NOT_ENOUGH_DATA_CREATE = "Недостаточно данных для создания учетной записи"
    COURIER_NOT_ENOUGH_DATA_LOGIN = "Недостаточно данных для входа"

    # Заказ
    ORDER_NOT_FOUND = "Заказа с таким id не существует"
    ORDER_TRACK_NOT_FOUND = "Заказ не найден"
    ORDER_NOT_ENOUGH_DATA_SEARCH = "Недостаточно данных для поиска"
    COURIER_ACCEPT_NOT_FOUND = "Курьера с таким id не существует"

    # Общее
    NOT_FOUND = "Not Found."
    SERVICE_UNAVAILABLE = "Service unavailable"

    @staticmethod
    def courier_with_id_not_found(courier_id: int) -> str:
        return f"Курьер с идентификатором {courier_id} не найден"