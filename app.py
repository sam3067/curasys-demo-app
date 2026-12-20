def apply_discount(price, percent):
    """Return the price after taking `percent` percent off."""
    return price - (price * percent / 100)


def order_total(items, discount_percent=0):
    """Total of all items (price x qty), with an optional percent discount."""
    subtotal = sum(item["price"] * item["qty"] for item in items)
    return round(apply_discount(subtotal, discount_percent), 2)


def free_shipping(total, threshold=500):
    """Orders at or above the threshold ship free."""
    return total >= threshold
