from prices.discount import sale_price


def test_half_price():
    assert sale_price(1000, 50) == 500
