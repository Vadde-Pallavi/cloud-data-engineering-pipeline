
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "sales.db"

st.set_page_config(
    page_title="Cloud Data Engineering Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Cloud Data Engineering Sales Dashboard")
st.caption("Sales Analytics | Python | SQL | SQLite | Pandas")

connection = sqlite3.connect(DB_FILE)

df = pd.read_sql_query("SELECT * FROM sales", connection)

connection.close()

# KPI Metrics
total_revenue = df["total_amount"].sum()
total_orders = len(df)
total_quantity = df["quantity"].sum()
best_product = (
    df.groupby("product")["quantity"].sum().idxmax()
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{total_revenue:,.2f}")
col2.metric("Total Orders", total_orders)
col3.metric("Quantity Sold", total_quantity)
col4.metric("Best-Selling Product", best_product)

st.divider()

# Product-wise Revenue
st.subheader("💰 Product-wise Revenue")

product_revenue = (
    df.groupby("product")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(product_revenue)

# Category-wise Revenue
st.subheader("📦 Category-wise Revenue")

category_revenue = (
    df.groupby("category")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(category_revenue)

# Sales Data
st.subheader("📋 Sales Data")

st.dataframe(df, use_container_width=True)

st.success("Dashboard loaded successfully!")
