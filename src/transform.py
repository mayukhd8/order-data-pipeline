def transform(valid_orders):
    total_sales = 0
    sales_per_user = {}
    sales_per_city = {}

    for order in valid_orders:
        match order["status"]:
            case "delivered":
                amount = order["amount"]

                total_sales += amount
                sales_per_user[order["user"]] = (
                    sales_per_user.get(order["user"], 0) + amount
                )
                sales_per_city[order["city"]] = (
                    sales_per_city.get(order["city"], 0) + amount
                )

            case _:
                continue

    return {
        "total_sales": total_sales,
        "sales_per_user": sales_per_user,
        "sales_per_city": sales_per_city
    }