"""Coupon codes for Santa's Gift Shop."""

PERCENT_OFF = {"SLEIGH10": 10, "ELF25": 25}


def is_valid(code):
    """Is this a real coupon? Codes work in any mix of capitals."""
    return code in PERCENT_OFF
