import numpy as np
import pandas as pd

np.random.seed(7)

categories = {
    "Electronics": (40, 400),
    "Home & Kitchen": (10, 120),
    "Clothing": (8, 90),
    "Beauty": (5, 60),
    "Sports": (15, 150),
    "Books": (4, 30),
    "Toys": (6, 70),
    "Grocery": (2, 25),
}
suppliers = ["Apex Traders", "Bluestar Supply", "Cityline Wholesale", "Delta Distributors", "Evergreen Imports"]

product_rows = []
product_number = 1
for category, price_range in categories.items():
    for _ in range(25):
        price = round(np.random.uniform(price_range[0], price_range[1]), 2)
        product_rows.append({
            "product_id": "P" + str(product_number).zfill(4),
            "product_name": category + " Item " + str(product_number),
            "category": category,
            "unit_price": price,
            "unit_cost": round(price * np.random.uniform(0.55, 0.8), 2),
            "supplier": np.random.choice(suppliers),
            "lead_time_days": int(np.random.choice([3, 5, 7, 10, 14])),
        })
        product_number = product_number + 1

products = pd.DataFrame(product_rows)

regions = ["North", "South", "East", "West", "Central"]
region_weights = [0.22, 0.25, 0.20, 0.23, 0.10]

n_orders = 45500
popularity = np.random.dirichlet(np.ones(len(products)) * 2)
chosen_products = np.random.choice(products["product_id"], size=n_orders, p=popularity)

order_dates = pd.to_datetime("2025-07-01") + pd.to_timedelta(np.random.randint(0, 180, size=n_orders), unit="D")

orders = pd.DataFrame({
    "order_id": ["ORD" + str(i).zfill(6) for i in range(1, n_orders + 1)],
    "order_date": order_dates.strftime("%Y-%m-%d"),
    "customer_id": ["C" + str(x).zfill(5) for x in np.random.randint(1, 12000, size=n_orders)],
    "product_id": chosen_products,
    "region": np.random.choice(regions, size=n_orders, p=region_weights),
    "quantity": np.random.choice([1, 2, 3, 4, 5], size=n_orders, p=[0.55, 0.22, 0.12, 0.07, 0.04]),
    "fulfilled": np.random.choice([1, 0], size=n_orders, p=[0.96, 0.04]),
})

units_sold = orders.groupby("product_id")["quantity"].sum()
inventory_rows = []
for product_id in products["product_id"]:
    sold = units_sold.get(product_id, 0)
    average_per_month = sold / 6
    stock_factor = np.random.choice([0.2, 0.7, 1.2, 1.8, 3.5], p=[0.10, 0.25, 0.30, 0.20, 0.15])
    stock = int(average_per_month * stock_factor)
    inventory_rows.append({
        "product_id": product_id,
        "stock_on_hand": stock,
        "reorder_level": int(average_per_month * 0.5),
    })

inventory = pd.DataFrame(inventory_rows)

products.to_csv("data/products.csv", index=False)
orders.to_csv("data/orders.csv", index=False)
inventory.to_csv("data/inventory.csv", index=False)

print("Products:", len(products))
print("Orders:", len(orders))
print("Inventory rows:", len(inventory))
