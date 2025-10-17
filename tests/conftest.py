from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
import pytest
import data


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def mock_bun():
    bun = Mock(spec=Bun)
    bun.get_name.return_value = data.bun_data["name"]
    bun.get_price.return_value = data.bun_data["price"]
    return bun


@pytest.fixture
def mock_ingredient_sauce():
    ingredient = Mock(spec=Ingredient)
    ingredient.get_type.return_value = data.ingredient_sauce_data["type"]
    ingredient.get_name.return_value = data.ingredient_sauce_data["name"]
    ingredient.get_price.return_value = data.ingredient_sauce_data["price"]
    return ingredient


@pytest.fixture
def mock_ingredient_filling():
    ingredient = Mock(spec=Ingredient)
    ingredient.get_type.return_value = data.ingredient_filling_data["type"]
    ingredient.get_name.return_value = data.ingredient_filling_data["name"]
    ingredient.get_price.return_value = data.ingredient_filling_data["price"]
    return ingredient
