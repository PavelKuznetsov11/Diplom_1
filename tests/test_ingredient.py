from praktikum.ingredient import Ingredient
from data import Data

class TestIngredient:

    def test_get_name(self):
        ingredient = Ingredient(Data.INGREDIENT_SAUCE, Data.INGREDIENT_NAME, 
                                Data.INGREDIENT_PRICE)
        assert ingredient.get_name() == Data.INGREDIENT_NAME

    def test_get_price(self):
        ingredient = Ingredient(Data.INGREDIENT_FILLING, Data.INGREDIENT_NAME, 
                                Data.INGREDIENT_PRICE)
        assert ingredient.get_price() == Data.INGREDIENT_PRICE

    def test_get_type(self):
        ingredient = Ingredient(Data.INGREDIENT_SAUCE, Data.INGREDIENT_NAME,
                                Data.INGREDIENT_PRICE)
        assert ingredient.get_type() == Data.INGREDIENT_SAUCE

