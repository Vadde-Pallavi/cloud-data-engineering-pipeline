
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "sales.db"

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

queries = {
    "Total Revenue": """
        SELECT SUM(total_amount)
        FROM sales
    """,

    "Product-wise Revenue": """
        SELECT product, SUM(total_amount)
        FROM sales
        GROUP BY product
        ORDER BY SUM(total_amount) DESC
    """,

    "Category-wise Revenue": """
        SELECT category, SUM(total_amount)
        FROM sales
        GROUP BY category
        ORDER BY SUM(total_amount) DESC
    """,

    "Total Quantity Sold": """
        SELECT SUM(quantity)
        FROM sales
    """
}

for title, query in queries.items():
    print(f"\n--- {title} ---")
    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

connection.close()
