"""Tests for your fixed copy of pricing.py (Task 5, last step).

1. Copy pricing.py to a new file in this folder called pricing_fixed.py.
2. In pricing_fixed.py, fix ONE bug that your tests found. Leave pricing.py
   as it is, so your bug list still matches it.
3. Copy the test that found the bug into this file, and change it so that it
   calls pricing_fixed. For example, line_total(125.00, 3) becomes
   pricing_fixed.line_total(125.00, 3).
4. Run:  python -m pytest test_fixed.py -v

Until pricing_fixed.py exists, pytest skips this whole file.
"""
import pytest

pricing_fixed = pytest.importorskip("pricing_fixed")


def test_fixed_copy_still_adds_up_a_cart():
    # A fix must not break what already worked.
    assert pricing_fixed.subtotal([(125.00, 2), (99.90, 1)]) == 349.90


def test_delivery_is_free_at_exactly_999():
    assert pricing_fixed.delivery_fee(999.00) == 0.00
