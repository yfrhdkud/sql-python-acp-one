import sqlite3 as sql
import pandas as pd

conn = sql.connect("database.sqlite")

tables = pd.read_sql(
    """SELECT * FROM sqlite_master WHERE type = 'table';""", conn
)

for tableN in tables['name']:
    print(f"\nData in table: {tableN}")
    data = pd.read_sql(f"SELECT * FROM {tableN}", conn)
    print(data)
