import pandas as pd
import sqlite3

df = pd.read_csv("data/raw/stock_data.csv")

conn = sqlite3.connect("database/market.db")

df.to_sql(
    "stock_data",
    conn,
    if_exists="append",
    index=False
)

conn.close()

print("Data loaded successfully")