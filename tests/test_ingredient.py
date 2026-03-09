from praktikum.ingredient import Ingredient


class TestIngredient:

    SAUCE = 'SAUCE'
    FILLING = 'FILLING'
    NAME = 'Ingredient'
    PRICE = 10

    def test_get_name(self):
        ingredient = Ingredient(self.SAUCE, self.NAME, self.PRICE)
        assert ingredient.get_name() == self.NAME

    def test_get_price(self):
        ingredient = Ingredient(self.FILLING, self.NAME, self.PRICE)
        assert ingredient.get_price() == self.PRICE

    def test_get_type(self):
        ingredient = Ingredient(self.SAUCE, self.NAME, self.PRICE)
        assert ingredient.get_type() == self.SAUCE

