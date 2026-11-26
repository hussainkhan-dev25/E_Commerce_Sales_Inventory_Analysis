import os
import sqlite3
import pandas as pd

connection = sqlite3.connect("ecommerce.db")
query_files = sorted(os.listdir("sql"))

for file_name in query_files:
    if not file_name.endswith(".sql"):
        continue
    with open(os.path.join("sql", file_name)) as file:
        query = file.read()
    result = pd.read_sql_query(query, connection)
    output_name = file_name.replace(".sql", ".csv")
    result.to_csv(os.path.join("output", output_name), index=False)
    print(file_name, "->", len(result), "rows")

connection.close()
