import pytest
from praktikum.database import Database
from unittest.mock import Mock
from data import Data

class TestDatabase:

    @pytest.mark.parametrize('name, price, ind', Data.DATABASE_BUN)
    def test_available_buns(self, name, price, ind):
        database = Database()
        mock_bun = Mock()
        mock_bun.get_name.return_value = name
        mock_bun.get_price.return_value = price
        assert database.available_buns()[ind].get_name() == name
        assert database.available_buns()[ind].get_price() == price

    @pytest.mark.parametrize('type, name, price, ind', Data.DATABASE_INGREDIENT)
    def test_available_ingredients(self, type, name, price, ind):
        database = Database()
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = type
        mock_ingredient.get_name.return_value = name
        mock_ingredient.get_price.return_value = price
        assert database.available_ingredients()[ind].get_type() == type
        assert database.available_ingredients()[ind].get_name() == name
        assert database.available_ingredients()[ind].get_price() == price

