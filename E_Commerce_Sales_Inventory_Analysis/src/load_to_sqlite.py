import sqlite3
import pandas as pd

connection = sqlite3.connect("ecommerce.db")

products = pd.read_csv("data/products.csv")
orders = pd.read_csv("data/orders.csv")
inventory = pd.read_csv("data/inventory.csv")

products.to_sql("products", connection, if_exists="replace", index=False)
orders.to_sql("orders", connection, if_exists="replace", index=False)
inventory.to_sql("inventory", connection, if_exists="replace", index=False)

connection.execute("CREATE INDEX IF NOT EXISTS idx_orders_product ON orders(product_id)")
connection.execute("CREATE INDEX IF NOT EXISTS idx_orders_date ON orders(order_date)")
connection.commit()

for table_name in ["products", "orders", "inventory"]:
    count = connection.execute("SELECT COUNT(*) FROM " + table_name).fetchone()[0]
    print(table_name, "rows loaded:", count)

connection.close()
