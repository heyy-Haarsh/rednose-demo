from shop import shipping, split_bill, subtotal, total


def test_subtotal():
    assert subtotal([("bell", 1000, 3), ("star", 500, 2)]) == 4000


def test_small_order_pays_shipping():
    assert total([("bell", 1000, 1)]) == 5900


def test_large_order_ships_free():
    assert shipping(60_000) == 0


def test_even_split():
    assert split_bill(900, 3) == [300, 300, 300]
