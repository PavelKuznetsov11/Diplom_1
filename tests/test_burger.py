import pytest
from unittest.mock import Mock
from praktikum.burger import Burger

class TestBurger:
    BUN_NAME = ['black bun', 'white_bun', 'red bun']
    BUN_PRICE = [100, 200, 300]
    SAUCE = 'SAUCE'
    FILLING = 'FILLING'
    INGREDIENT_PRICE = [100, 200, 300]
    INGREDIENT_NAME = ['hot_sauce', 'sour_cream', 'cutlet']

    def test_set_buns(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = self.BUN_NAME[0]
        mock_bun.get_price.return_value = self.BUN_PRICE[0]
        burger.set_buns(mock_bun)
        assert burger.bun.get_name() == self.BUN_NAME[0]
        assert burger.bun.get_price() == self.BUN_PRICE[0]


    def test_add_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = self.SAUCE
        mock_ingredient.get_name.return_value = self.INGREDIENT_NAME[0]
        mock_ingredient.get_price.return_value = self.INGREDIENT_PRICE[0]
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients[0].get_name() == self.INGREDIENT_NAME[0]
        assert burger.ingredients[0].get_price() == self.INGREDIENT_PRICE[0]
        assert burger.ingredients[0].get_type() == self.SAUCE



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
            mock_ingredient.get_type.return_value = self.FILLING
            mock_ingredient.get_name.return_value = self.INGREDIENT_NAME[i]
            mock_ingredient.get_price.return_value = self.INGREDIENT_PRICE[i]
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
        mock_bun.get_price.return_value = self.BUN_PRICE[0]
        burger.set_buns(mock_bun)

        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = self.INGREDIENT_PRICE[0]
        burger.add_ingredient(mock_ingredient)
        expected_price = self.BUN_PRICE[0] * 2 + self.INGREDIENT_PRICE[0]
        assert burger.get_price() == expected_price

    def test_get_price_no_ingredients(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = self.BUN_PRICE[0]
        burger.set_buns(mock_bun)

        assert burger.get_price() == self.BUN_PRICE[0] * 2

    def test_get_price_no_bun(self):
        burger = Burger()

        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = self.INGREDIENT_PRICE[0]
        burger.add_ingredient(mock_ingredient)

        with pytest.raises(AttributeError):
            burger.get_price()


    def test_get_receipt(self):
        expected_receipt = []
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = self.BUN_NAME[0]
        mock_bun.get_price.return_value = self.BUN_PRICE[0]
        expected_receipt.append(f'(==== {self.BUN_NAME[0]} ====)')
        burger.set_buns(mock_bun)

        for i in range(2):
             mock_ingredient = Mock()
             mock_ingredient.get_type.return_value = self.FILLING if i == 0 else self.SAUCE
             mock_ingredient.get_name.return_value = self.INGREDIENT_NAME[i]
             mock_ingredient.get_price.return_value = self.INGREDIENT_PRICE[i]
             expected_receipt.append(f'= {str(mock_ingredient.get_type()).lower()} {mock_ingredient.get_name()} =')
             burger.add_ingredient(mock_ingredient)
        expected_receipt.append(f'(==== {self.BUN_NAME[0]} ====)\n')
        expected_receipt.append(f'Price: {self.BUN_PRICE[0] * 2 + self.INGREDIENT_PRICE[0] + self.INGREDIENT_PRICE[1]}')
        assert burger.get_receipt() == '\n'.join(expected_receipt)





    