from shop import shipping, total


def test_exactly_500_ships_free():
    assert shipping(50_000) == 0


def test_total_exactly_500_has_no_shipping():
    assert total([("bell", 25_000, 2)]) == 50_000
