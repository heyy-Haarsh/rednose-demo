"""Santa's Gift Shop: a tiny checkout library. All money is in whole paise."""

FREE_SHIPPING_FROM = 50_000  # orders of Rs 500 or more ship free
SHIPPING_FEE = 4_900


def subtotal(items):
    """items is a list of (name, unit_price, quantity)."""
    return sum(price * qty for _, price, qty in items)


def shipping(amount):
    """Orders of Rs 500 or more ship free."""
    if amount > FREE_SHIPPING_FROM:
        return 0
    return SHIPPING_FEE


def total(items):
    amount = subtotal(items)
    return amount + shipping(amount)


def split_bill(amount, people):
    """Split a bill into whole-paise shares that add up to the full amount."""
    share, extra = divmod(amount, people)
    return [share + 1] * extra + [share] * (people - extra)
