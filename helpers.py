import random
import string

import allure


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


def courier_with_id_not_found(courier_id: int) -> str:
    """Формирует текст ошибки для несуществующего courierId."""
    return f"Курьер с идентификатором {courier_id} не найден"