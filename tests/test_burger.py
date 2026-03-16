import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from data import Data

class TestBurger:

    def test_set_buns(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = Data.BURGER_BUN_NAME[0]
        mock_bun.get_price.return_value = Data.BURGER_BUN_PRICE[0]
        burger.set_buns(mock_bun)
        assert burger.bun.get_name() == Data.BURGER_BUN_NAME[0]
        assert burger.bun.get_price() == Data.BURGER_BUN_PRICE[0]


    def test_add_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = Data.BURGER_SAUCE
        mock_ingredient.get_name.return_value = Data.BURGER_INGREDIENT_NAME[0]
        mock_ingredient.get_price.return_value = Data.BURGER_INGREDIENT_PRICE[0]
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients[0].get_name() == Data.BURGER_INGREDIENT_NAME[0]
        assert burger.ingredients[0].get_price() == Data.BURGER_INGREDIENT_PRICE[0]
        assert burger.ingredients[0].get_type() == Data.BURGER_SAUCE



    @pytest.mark.parametrize('inds', (0, 1, 2))
    def test_remove_ingredient(self, inds):
        burger = Burger()
        for i in range(3):
            mock_ingredient = Mock()
            burger.add_ingredient(mock_ingredient)

        burger.remove_ingredient(inds)
        assert len(burger.ingredients) == 2

    def test_remove_ingredient_index_error(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        
        with pytest.raises(IndexError):
            burger.remove_ingredient(10)

    @pytest.mark.parametrize('inds_old, inds_new', [(1, 0), (2, 0), (0, 2)])
    def test_move_ingredient(self, inds_new, inds_old):
        expected = []
        burger = Burger()
        for i in range(3):
            mock_ingredient = Mock()
            mock_ingredient.get_type.return_value = Data.BURGER_FILLING
            mock_ingredient.get_name.return_value = Data.BURGER_INGREDIENT_NAME[i]
            mock_ingredient.get_price.return_value = Data.BURGER_INGREDIENT_PRICE[i]
            burger.add_ingredient(mock_ingredient)
            if i == inds_old:
                expected.append(mock_ingredient)
        burger.move_ingredient(inds_old, inds_new)
        assert burger.ingredients[inds_new].get_name() == expected[0].get_name()
        assert burger.ingredients[inds_new].get_price() == expected[0].get_price()
        assert burger.ingredients[inds_new].get_type() == expected[0].get_type()

    def test_move_ingredient_index_error(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)

        with pytest.raises(IndexError):
            burger.move_ingredient(10, 0)

    def test_get_price(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = Data.BURGER_BUN_PRICE[0]
        burger.set_buns(mock_bun)

        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = Data.BURGER_INGREDIENT_PRICE[0]
        burger.add_ingredient(mock_ingredient)
        expected_price = Data.BURGER_BUN_PRICE[0] * 2 + Data.BURGER_INGREDIENT_PRICE[0]
        assert burger.get_price() == expected_price

    def test_get_price_no_ingredients(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = Data.BURGER_BUN_PRICE[0]
        burger.set_buns(mock_bun)

        assert burger.get_price() == Data.BURGER_BUN_PRICE[0] * 2

    def test_get_price_no_bun(self):
        burger = Burger()

        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = Data.BURGER_INGREDIENT_PRICE[0]
        burger.add_ingredient(mock_ingredient)

        with pytest.raises(AttributeError):
            burger.get_price()


    def test_get_receipt(self):
        expected_receipt = []
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = Data.BURGER_BUN_NAME[0]
        mock_bun.get_price.return_value = Data.BURGER_BUN_PRICE[0]
        expected_receipt.append(f'(==== {Data.BURGER_BUN_NAME[0]} ====)')
        burger.set_buns(mock_bun)

        for i in range(2):
             mock_ingredient = Mock()
             mock_ingredient.get_type.return_value = Data.BURGER_FILLING if i == 0 else Data.BURGER_SAUCE
             mock_ingredient.get_name.return_value = Data.BURGER_INGREDIENT_NAME[i]
             mock_ingredient.get_price.return_value = Data.BURGER_INGREDIENT_PRICE[i]
             expected_receipt.append(f'= {str(mock_ingredient.get_type()).lower()} {mock_ingredient.get_name()} =')
             burger.add_ingredient(mock_ingredient)
        expected_receipt.append(f'(==== {Data.BURGER_BUN_NAME[0]} ====)\n')
        expected_receipt.append(f'Price: {Data.BURGER_BUN_PRICE[0] * 2 + Data.BURGER_INGREDIENT_PRICE[0] + Data.BURGER_INGREDIENT_PRICE[1]}')
        assert burger.get_receipt() == '\n'.join(expected_receipt)





    