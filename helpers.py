import random
import string
import time

import allure
import requests

from data import Urls


@allure.step("Сгенерировать строку длиной {length}")
def generate_random_string(length: int = 10) -> str:
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


@allure.step("Сгенерировать данные курьера")
def generate_courier_payload() -> dict:
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string(),
    }


def _request(method: str, url: str, retries: int = 3, delay: float = 2.0, **kwargs):
    """
    HTTP-запрос с ретраями на 5xx и сетевые ошибки.
    Если все попытки провалились — пробрасывает последнее исключение.
    """
    last_exc = None
    for _ in range(retries):
        try:
            response = requests.request(method, url, timeout=15, **kwargs)
        except requests.exceptions.RequestException as exc:
            last_exc = exc
            time.sleep(delay)
            continue

        if 500 <= response.status_code < 600:
            time.sleep(delay)
            continue

        return response

    if last_exc is not None:
        raise last_exc
    raise RuntimeError(f"Запрос {method} {url} не удался за {retries} попыток")


@allure.step("Создать курьера: {payload}")
def create_courier(payload: dict):
    return _request("POST", Urls.COURIER, data=payload)


@allure.step("Залогинить курьера: login={login}")
def login_courier(login: str, password: str):
    return _request("POST", Urls.COURIER_LOGIN, data={"login": login, "password": password})


@allure.step("Залогинить курьера с неполными данными: {payload}")
def login_courier_raw(payload: dict):
    return _request("POST", Urls.COURIER_LOGIN, data=payload)


@allure.step("Удалить курьера id={courier_id}")
def delete_courier(courier_id: int):
    return _request("DELETE", f"{Urls.COURIER}/{courier_id}")


@allure.step("Удалить курьера без id")
def delete_courier_without_id():
    return _request("DELETE", Urls.COURIER)


@allure.step("Создать заказ")
def create_order(payload: dict):
    return _request("POST", Urls.ORDERS, json=payload)


@allure.step("Отменить заказ: track={track}")
def cancel_order(track: int):
    return _request("PUT", Urls.ORDERS_CANCEL, params={"track": track})


@allure.step("Получить список заказов")
def get_orders(limit: int = 10, page: int = 0, courier_id: int = None):
    params = {"limit": limit, "page": page}
    if courier_id is not None:
        params["courierId"] = courier_id
    return _request("GET", Urls.ORDERS, params=params)


@allure.step("Получить заказ по треку: t={track}")
def get_order_by_track(track: int):
    return _request("GET", Urls.ORDERS_TRACK, params={"t": track})


@allure.step("Получить заказ без трека")
def get_order_by_track_raw():
    return _request("GET", Urls.ORDERS_TRACK)


@allure.step("Получить id заказа по треку: t={track}")
def get_order_id_by_track(track: int) -> int:
    return get_order_by_track(track).json()["order"]["id"]


@allure.step("Принять заказ: order_id={order_id}, courierId={courier_id}")
def accept_order(order_id: int, courier_id: int = None):
    params = {}
    if courier_id is not None:
        params["courierId"] = courier_id
    return _request("PUT", f"{Urls.ORDERS_ACCEPT}/{order_id}", params=params)


@allure.step("Принять заказ без id заказа: courierId={courier_id}")
def accept_order_without_order_id(courier_id: int):
    return _request("PUT", Urls.ORDERS_ACCEPT, params={"courierId": courier_id})