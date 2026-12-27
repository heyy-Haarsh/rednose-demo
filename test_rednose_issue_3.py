from shop import split_bill


def test_uneven_split_adds_up_to_full_amount():
    shares = split_bill(100, 3)
    assert len(shares) == 3
    assert sum(shares) == 100
    assert all(isinstance(s, int) for s in shares)
    assert max(shares) - min(shares) <= 1
