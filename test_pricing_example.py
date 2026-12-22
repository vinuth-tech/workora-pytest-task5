"""An example test that passes. Add your own tests next to it, in this file or in new
files whose names start with test_."""
from pricing import order_total, subtotal


def test_subtotal_adds_every_line():
    assert subtotal([(125.00, 2), (99.90, 1)]) == 349.90


def test_small_order_pays_for_delivery():
    result = order_total([(125.00, 1)])
    assert result["delivery"] == 49.0
    assert result["total"] == 174.0
