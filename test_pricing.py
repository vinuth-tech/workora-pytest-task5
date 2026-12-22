"""Unit tests for pricing.py, written from the rules in requirements.md.

Workora Software Testing, Task 5. Run every test from this folder with:

    python -m pytest -v

Each rule has its own section below. Two sections are finished as models:
CA-2 shows pytest.raises, and PR-1 shows pytest.mark.parametrize.
Write the tests for the other rules the same way. Work out every expected
value from the rule in requirements.md, never from the code.
"""
import pytest

from pricing import (coupon_discount, delivery_fee, line_total, member_discount,
                     order_total, subtotal)


# CA-2  The quantity of each line can be any whole number from 1 to 10.
#       Anything else is an error: in pricing.py, a ValueError.

def test_quantity_of_11_is_refused():
    with pytest.raises(ValueError):
        line_total(125.00, 11)


@pytest.mark.parametrize("quantity", [1, 10])
def test_allowed_quantity_edges(quantity):
    assert line_total(125.00, quantity) == 125.00 * quantity


@pytest.mark.parametrize("quantity", [0, -1, 2.5])
def test_quantity_outside_rule_is_refused(quantity):
    with pytest.raises(ValueError):
        line_total(125.00, quantity)


# PR-1  Subtotal is the sum of price x quantity.

@pytest.mark.parametrize("cart, expected", [
    ([(125.00, 1)], 125.00),
    ([(125.00, 2), (99.90, 1)], 349.90),
    ([(449.00, 1), (899.00, 1), (1249.00, 1)], 2597.00),
    ([], 0.00),
])
def test_subtotal(cart, expected):
    assert subtotal(cart) == expected


# PR-2  Members get 10% off the subtotal.

@pytest.mark.parametrize("amount, is_member, expected", [
    (500.00, True, 50.00),
    (500.00, False, 0.00),
    (0.00, True, 0.00),
])
def test_member_discount(amount, is_member, expected):
    assert member_discount(amount, is_member) == expected


# PR-3  SAVE50 needs a subtotal of 500 or more, before any discount.

@pytest.mark.parametrize("amount, is_member, expected", [
    (499.99, False, 0.00),
    (500.00, False, 50.00),
    (500.01, False, 50.00),
    (500.00, True, 50.00),
])
def test_save50_boundary(amount, is_member, expected):
    assert coupon_discount("SAVE50", amount, is_member) == expected


# PR-4  WELCOME10 is only for visitors who are not members.

@pytest.mark.parametrize("is_member, expected", [(False, 89.90), (True, 0.00)])
def test_welcome10(is_member, expected):
    assert coupon_discount("WELCOME10", 899.00, is_member) == expected


# PR-5  Codes work in capital or small letters; other codes are refused.

def test_empty_code_gives_nothing():
    assert coupon_discount("", 500.00, False) == 0.00


@pytest.mark.parametrize("code", ["save50", "Save50"])
def test_code_in_small_letters(code):
    assert coupon_discount(code, 500.00, False) == 50.00


def test_unknown_code_is_refused():
    with pytest.raises(ValueError):
        coupon_discount("FREE100", 500.00, False)


# PR-6  Delivery is free from 999 rupees.

@pytest.mark.parametrize("amount, expected", [
    (998.99, 49.00),
    (999.00, 0.00),
    (999.01, 0.00),
])
def test_delivery_boundary(amount, expected):
    assert delivery_fee(amount) == expected


# PR-7  Round to the nearest paisa; half a paisa rounds up.

@pytest.mark.parametrize("amount, expected", [
    (333.33, 33.33),
    (99.99, 10.00),
    (100.05, 10.01),
])
def test_discount_is_rounded(amount, expected):
    assert member_discount(amount, True) == expected


# PR-8  Total = subtotal - member discount - coupon discount + delivery.

@pytest.mark.parametrize("cart, is_member, code, expected", [
    ([(125.00, 1)], False, "", 174.00),
    ([(125.00, 4)], False, "SAVE50", 499.00),
    ([(125.00, 4)], True, "SAVE50", 449.00),
    ([(1249.00, 1)], True, "", 1124.10),
    ([(899.00, 1)], True, "WELCOME10", 858.10),
])
def test_order_total(cart, is_member, code, expected):
    assert order_total(cart, is_member, code)["total"] == pytest.approx(expected)
