import pytest

from data import OrderData
from helpers import generate_courier_payload
from api_client import (
    create_courier,
    login_courier,
    delete_courier,
    create_order,
    cancel_order,
    get_order_id_by_track,
)


@pytest.fixture
def courier_payload():
    return generate_courier_payload()


@pytest.fixture
def created_courier():
    """Только данные — создание в тесте. Удаление после теста."""
    payload = generate_courier_payload()
    yield payload
    login_resp = login_courier(payload["login"], payload["password"])
    if login_resp.status_code == 200:
        delete_courier(login_resp.json()["id"])


@pytest.fixture
def courier():
    """
    Создаёт курьера, удаляет после теста.
    При 409 (логин занят) — пробует новый логин (до 3 попыток).
    """
    payload = None
    response = None
    for _ in range(3):
        payload = generate_courier_payload()
        response = create_courier(payload)
        if response.status_code == 201:
            break
        if response.status_code != 409:
            pytest.fail(f"Не удалось создать курьера: {response.status_code} {response.text}")

    if response.status_code != 201:
        pytest.fail(
            f"Не удалось создать курьера за 3 попытки: {response.status_code} {response.text}"
        )

    yield payload

    login_resp = login_courier(payload["login"], payload["password"])
    if login_resp.status_code == 200:
        delete_courier(login_resp.json()["id"])


@pytest.fixture
def courier_id(courier):
    login_resp = login_courier(courier["login"], courier["password"])
    if login_resp.status_code != 200:
        pytest.fail(f"Не удалось залогинить курьера: {login_resp.status_code}")
    return login_resp.json()["id"]


@pytest.fixture
def order_payload_factory():
    def factory(color=None):
        payload = {**OrderData.BASE_PAYLOAD}
        if color is not None:
            payload["color"] = color
        return payload
    return factory


@pytest.fixture
def created_order(order_payload_factory):
    payload = order_payload_factory()
    response = create_order(payload)
    if response.status_code != 201:
        pytest.fail(f"Не удалось создать заказ: {response.status_code} {response.text}")
    track = response.json()["track"]
    yield track
    cancel_order(track)


@pytest.fixture
def order_id(created_order):
    return get_order_id_by_track(created_order)


@pytest.fixture
def created_order_with_color(request, order_payload_factory):
    color = request.param
    payload = order_payload_factory(color=color)
    response = create_order(payload)
    if response.status_code != 201:
        pytest.fail(f"Не удалось создать заказ: {response.status_code}")
    yield response
    cancel_order(response.json()["track"])