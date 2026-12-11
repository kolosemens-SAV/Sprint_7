import random
import string
import time

import requests

from urls import Urls


def generate_random_string(length: int = 10) -> str:
    """Генерирует строку из букв нижнего регистра заданной длины."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_payload() -> dict:
    """Генерирует тело запроса для создания нового курьера."""
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string(),
    }


def request_with_retry(
    method: str,
    url: str,
    retries: int = 3,
    delay: float = 2.0,
    **kwargs,
):
    """
    Универсальный помощник: выполняет HTTP-запрос с ретраями.

    Обрабатывает нестабильность стенда:
      - 5xx (502/503/504) → ретрай;
      - ReadTimeout / ConnectionError → ретрай.

    Возвращает:
      - последний успешный ответ (2xx/4xx);
      - последний 5xx-ответ, если все попытки дали 5xx;
      - None, если все попытки завершились исключением.
    """
    last_response = None
    for _ in range(retries):
        try:
            last_response = requests.request(method, url, **kwargs)
        except requests.exceptions.RequestException:
            time.sleep(delay)
            continue

        if 500 <= last_response.status_code < 600:
            time.sleep(delay)
            continue

        return last_response

    return last_response


def register_new_courier_and_return_login_password(retries: int = 3) -> list:
    """
    Регистрирует нового курьера.
    Возвращает [login, password, firstName] при успехе, иначе [].
    """
    for _ in range(retries):
        payload = generate_courier_payload()
        response = request_with_retry("POST", Urls.COURIER, data=payload, timeout=15)
        if response is not None and response.status_code == 201:
            return [payload["login"], payload["password"], payload["firstName"]]
    return []


def login_courier(login: str, password: str):
    """Возвращает id курьера или None при неудаче."""
    response = request_with_retry(
        "POST",
        Urls.COURIER_LOGIN,
        data={"login": login, "password": password},
        timeout=15,
    )
    if response is not None and response.status_code == 200:
        return response.json().get("id")
    return None


def delete_courier(courier_id: int):
    """Удаляет курьера по id (id в path)."""
    return request_with_retry(
        "DELETE", f"{Urls.COURIER}/{courier_id}", timeout=15
    )