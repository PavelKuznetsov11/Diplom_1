import pytest
from praktikum.database import Database
from unittest.mock import Mock

class TestDatabase:

    BUN = [('black bun', 100, 0), ('white bun', 200, 1), ('red bun', 300, 2)]
    INGREDIENT = [('SAUCE', 'hot sauce', 100, 0), 
                  ('SAUCE', 'sour cream', 200, 1), 
                  ('SAUCE', 'chili sauce', 300, 2),
                  ('FILLING', 'cutlet', 100, 3), 
                  ('FILLING', 'dinosaur', 200, 4), 
                  ('FILLING', 'sausage', 300, 5)]

    @pytest.mark.parametrize('name, price, ind', BUN)
    def test_available_buns(self, name, price, ind):
        database = Database()
        mock_bun = Mock()
        mock_bun.get_name.return_value = name
        mock_bun.get_price.return_value = price
        assert database.available_buns()[ind].get_name() == name
        assert database.available_buns()[ind].get_price() == price

    @pytest.mark.parametrize('type, name, price, ind', INGREDIENT)
    def test_available_ingredients(self, type, name, price, ind):
        database = Database()
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = type
        mock_ingredient.get_name.return_value = name
        mock_ingredient.get_price.return_value = price
        assert database.available_ingredients()[ind].get_type() == type
        assert database.available_ingredients()[ind].get_name() == name
        assert database.available_ingredients()[ind].get_price() == price

