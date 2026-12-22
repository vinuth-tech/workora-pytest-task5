"""Price rules for the demo shop, written in Python for Workora Software Testing Task 5.

The rules are in requirements.md: CA-2 and PR-1 to PR-8. Write your tests from the
requirements, not from this code, and let the tests tell you where the code is wrong.

Amounts are in rupees. A cart is a list of (price, quantity) pairs, for example
[(125.00, 2), (99.90, 1)].
"""

MAX_QUANTITY = 10
MEMBER_RATE = 0.10
WELCOME10_RATE = 0.10
SAVE50_AMOUNT = 50.0
SAVE50_MINIMUM = 500.0
FREE_DELIVERY_FROM = 999.0
DELIVERY_FEE = 49.0
COUPONS = ("SAVE50", "WELCOME10")


def to_paise(amount):
    """Cut an amount to two decimal places."""
    return int(amount * 100) / 100


def line_total(price, quantity):
    """Price of one cart line. Raises ValueError if the quantity is not allowed."""
    if not isinstance(quantity, int) or quantity < 0 or quantity > MAX_QUANTITY:
        raise ValueError("quantity must be a whole number from 1 to 10")
    return round(price * quantity, 2)


def subtotal(cart):
    """Sum of every line in the cart."""
    return round(sum(line_total(price, quantity) for price, quantity in cart), 2)


def member_discount(amount, is_member):
    """10% off for members, 0 for everyone else."""
    if not is_member:
        return 0.0
    return to_paise(amount * MEMBER_RATE)


def coupon_discount(code, subtotal_amount, is_member):
    """Discount for one coupon code. An empty code gives 0.

    Raises ValueError for a code that is not a coupon.
    """
    if not code:
        return 0.0
    if code not in COUPONS:
        raise ValueError(f"unknown coupon code: {code}")
    if code == "SAVE50":
        after_member = subtotal_amount - member_discount(subtotal_amount, is_member)
        return SAVE50_AMOUNT if after_member >= SAVE50_MINIMUM else 0.0
    return to_paise(subtotal_amount * WELCOME10_RATE)


def delivery_fee(amount_after_discounts):
    """49 rupees below the free-delivery amount, otherwise free."""
    return 0.0 if amount_after_discounts >= FREE_DELIVERY_FROM else DELIVERY_FEE


def order_total(cart, is_member=False, code=""):
    """Work out every amount for an order and return them in a dict."""
    sub = subtotal(cart)
    member = member_discount(sub, is_member)
    coupon = coupon_discount(code, sub, is_member)
    after_discounts = round(sub - member - coupon, 2)
    delivery = delivery_fee(after_discounts)
    return {
        "subtotal": sub,
        "member_discount": member,
        "coupon_discount": coupon,
        "delivery": delivery,
        "total": round(after_discounts + delivery, 2),
    }
