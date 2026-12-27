"""Loyalty points for Santa's Gift Shop."""

PAISE_PER_POINT = 10_000


def points_for(amount):
    """Customers earn 1 point for every full Rs 100 they spend."""
    return round(amount / PAISE_PER_POINT)
