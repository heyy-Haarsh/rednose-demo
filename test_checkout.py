from checkout import amount_due
from coupons import is_valid


def test_real_code():
    assert is_valid("ELF25")
    assert amount_due([("train", 100_000, 1)], "ELF25") == 75_000


def test_made_up_code():
    assert not is_valid("FREESTUFF")
    assert amount_due([("train", 100_000, 1)], "FREESTUFF") == 100_000
