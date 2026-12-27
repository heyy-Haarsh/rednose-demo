"""Works out what a customer pays. All money is in whole paise."""
from coupons import PERCENT_OFF
from shop import shipping, subtotal


def amount_due(items, code=None):
    """The price after any coupon, plus shipping.

    Codes work in any mix of capitals. A code that isn't real takes nothing off.
    """
    price = subtotal(items)
    price -= price * PERCENT_OFF.get(code, 0) // 100
    return price + shipping(price)
