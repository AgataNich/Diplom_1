import pytest
from praktikum.praktikum import Ingredient
from tests import data


class TestBurger:

    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun


    def test_add_ingredient(self, burger, mock_ingredient_sauce):
        burger.add_ingredient(mock_ingredient_sauce)
        assert burger.ingredients == [mock_ingredient_sauce]


    def test_remove_ingredient(self, burger, mock_ingredient_sauce, mock_ingredient_filling):
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        burger.remove_ingredient(0)
        assert burger.ingredients == [mock_ingredient_filling]


    def test_move_ingredient(self, burger, mock_ingredient_sauce, mock_ingredient_filling):
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        burger.move_ingredient(0, 1)
        assert burger.ingredients == [mock_ingredient_filling, mock_ingredient_sauce]


    @pytest.mark.parametrize("ingredients, expected_price", data.price_test_cases)
    def test_get_price(self, burger, mock_bun, ingredients, expected_price):
        burger.set_buns(mock_bun)
        for ingridient_type, name, price in ingredients:
            ingredient = Ingredient(ingridient_type, name, price)
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price


    def test_get_receipt(self, burger, mock_bun, mock_ingredient_sauce, mock_ingredient_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)

        receipt = burger.get_receipt()

        expected_receipt = (
            f"(==== {data.bun_data['name']} ====)\n"
            f"= {data.ingredient_sauce_data['type'].lower()} {data.ingredient_sauce_data['name']} =\n"
            f"= {data.ingredient_filling_data['type'].lower()} {data.ingredient_filling_data['name']} =\n"
            f"(==== {data.bun_data['name']} ====)\n\n"
            f"Price: {burger.get_price()}"
        )

        assert receipt == expected_receipt