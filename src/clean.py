def clean(data):
    valid_orders = []
    invalid_orders = []

    for order in data:
        try:
            amount = int(order["amount"])
            order["amount"] = amount
            valid_orders.append(order)
        except ValueError:
            invalid_orders.append(order)

    return valid_orders, invalid_orders