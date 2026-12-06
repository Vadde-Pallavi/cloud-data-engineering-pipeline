
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "sales.db"
REPORT_DIR = BASE_DIR / "data" / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(DB_FILE)

# Overall sales summary
summary = pd.read_sql_query("""
SELECT
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS average_order_value
FROM sales
""", connection)

# Product-wise revenue
product_report = pd.read_sql_query("""
SELECT
    product,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC
""", connection)

# Category-wise revenue
category_report = pd.read_sql_query("""
SELECT
    category,
    SUM(total_amount) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC
""", connection)

connection.close()

summary.to_csv(REPORT_DIR / "sales_summary.csv", index=False)
product_report.to_csv(REPORT_DIR / "product_report.csv", index=False)
category_report.to_csv(REPORT_DIR / "category_report.csv", index=False)

print("Sales reports generated successfully!")
print(f"Total Revenue: {summary['total_revenue'][0]}")
print(f"Reports saved at: {REPORT_DIR}")
