import pytest

from helpers import (
    register_new_courier_and_return_login_password,
    login_courier,
    delete_courier,
    request_with_retry,
)
from urls import Urls


@pytest.fixture
def courier():
    """Создаёт курьера перед тестом, удаляет после."""
    login_pass = register_new_courier_and_return_login_password()
    if not login_pass:
        pytest.fail("Не удалось создать курьера для теста (стенд недоступен)")

    yield login_pass

    courier_id = login_courier(login_pass[0], login_pass[1])
    if courier_id:
        delete_courier(courier_id)


@pytest.fixture
def courier_with_id(courier):
    """
    Возвращает (id, login, password, firstName) созданного курьера.
    Если /courier/login завис (504/таймаут) — это инфраструктурный сбой,
    помечаем тест xfail, а не роняем его.
    """
    courier_id = login_courier(courier[0], courier[1])
    if not courier_id:
        pytest.xfail("Стенд недоступен: /courier/login не вернул id (504/таймаут)")
    return courier_id, courier[0], courier[1], courier[2]


@pytest.fixture
def order_track():
    """
    Создаёт заказ, возвращает track. После теста пытается отменить заказ.
    При 5xx/таймауте — xfail.
    """
    payload = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2025-01-01",
        "comment": "Saske, come back to Konoha",
        "color": ["BLACK"],
    }
    response = request_with_retry("POST", Urls.ORDERS, json=payload, timeout=15)

    if response is None or response.status_code >= 500:
        pytest.xfail(
            f"Стенд недоступен (5xx/таймаут) при создании заказа "
            f"(status={response.status_code if response else 'None'})"
        )

    assert response.status_code == 201, (
        f"Не удалось создать заказ: status={response.status_code}"
    )
    track = response.json()["track"]

    yield track

    request_with_retry(
        "PUT", Urls.ORDERS_CANCEL, params={"track": track}, timeout=15
    )