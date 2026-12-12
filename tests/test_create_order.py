import allure
import pytest

from data import OrderData


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с цветом {color}")
    @pytest.mark.parametrize(
        "created_order_with_color",
        [["BLACK"], ["GREY"], ["BLACK", "GREY"], []],
        indirect=True,
        ids=["only_black", "only_grey", "both_colors", "no_color"],
    )
    def test_create_order_with_colors(self, created_order_with_color):
        response = created_order_with_color
        assert response.status_code == 201
        body = response.json()
        assert "track" in body
        assert isinstance(body["track"], int)