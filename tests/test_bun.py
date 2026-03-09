from praktikum.bun import Bun

class TestBun:

    NAME = 'Bun'
    PRICE = 10

    def test_bun_get_name(self):
        bun = Bun(self.NAME, self.PRICE)
        assert bun.get_name() == self.NAME

    def test_bun_get_price(self):
        bun = Bun(self.NAME, self.PRICE)
        assert bun.get_price() == self.PRICE

    