
import sqlite3
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# CSV file
CSV_FILE = BASE_DIR / "data" / "processed" / "cleaned_sales.csv"

# Database file
DB_FILE = BASE_DIR / "sales.db"

# Read cleaned CSV data
df = pd.read_csv(CSV_FILE)

# Connect to SQLite database
connection = sqlite3.connect(DB_FILE)

# Load CSV data into database table
df.to_sql("sales", connection, if_exists="replace", index=False)

# Check number of records loaded
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM sales")

record_count = cursor.fetchone()[0]

print("Data loaded into SQLite successfully!")
print(f"Records loaded: {record_count}")

connection.close()
