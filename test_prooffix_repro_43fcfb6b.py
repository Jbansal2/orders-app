from app.orders import average_order_value


def test_average_order_value_with_no_orders_is_zero():
    assert average_order_value([]) == 0
