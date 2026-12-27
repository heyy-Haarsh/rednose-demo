from delivery import delivery_days


def test_typical_distances():
    assert delivery_days(4) == 1
    assert delivery_days(30) == 3
    assert delivery_days(200) == 7
