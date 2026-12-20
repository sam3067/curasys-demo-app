from app import apply_discount, order_total, free_shipping


def test_apply_discount_percent():
    assert apply_discount(200, 10) == 180


def test_order_total_no_discount():
    items = [{"price": 100, "qty": 2}, {"price": 50, "qty": 1}]
    assert order_total(items) == 250


def test_order_total_with_discount():
    items = [{"price": 100, "qty": 2}, {"price": 50, "qty": 1}]
    assert order_total(items, 20) == 200


def test_free_shipping_boundary():
    assert free_shipping(500) is True
    assert free_shipping(499.99) is False
