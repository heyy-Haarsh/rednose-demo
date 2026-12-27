"""Delivery times for Santa's Gift Shop."""


def delivery_days(km):
    """Up to 10 km takes 1 day. Up to 50 km takes 3 days. Farther takes 7 days."""
    if km < 10:
        return 1
    if km <= 50:
        return 3
    return 7
