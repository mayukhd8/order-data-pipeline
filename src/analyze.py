def analyze(data):
    sales_per_user = data["sales_per_user"]
    sales_per_city = data["sales_per_city"]

    top_user = max(sales_per_user.items(), key=lambda x: x[1])
    top_city = max(sales_per_city.items(), key=lambda x: x[1])

    top_2_users = sorted(
        sales_per_user.items(),
        key=lambda x: x[1],
        reverse=True
    )[:2]

    return {
        "top_user": top_user,
        "top_city": top_city,
        "top_2_users": top_2_users
    }