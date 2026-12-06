import pandas as pd

# Step 1: Read raw data
df = pd.read_csv("data/raw/sales.csv")

print("Original Data:")
print(df)

# Step 2: Remove duplicate records
df = df.drop_duplicates()

# Step 3: Handle missing values
df = df.dropna()

# Step 4: Convert order date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# Step 5: Calculate total revenue
df["total_amount"] = df["quantity"] * df["price"]

# Step 6: Save processed data
df.to_csv("data/processed/cleaned_sales.csv", index=False)

print("\nProcessed Data:")
print(df)

print("\nETL transformation completed successfully!")