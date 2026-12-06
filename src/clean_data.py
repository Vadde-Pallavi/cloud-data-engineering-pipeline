
import pandas as pd

# Step 1: Read raw test data
df = pd.read_csv("data/raw/test_sales.csv")

print("Original records:", len(df))

# Step 2: Create a column to store rejection reasons
df["rejection_reason"] = ""

# Step 3: Check missing customer IDs
df.loc[
    df["customer_id"].isna() | (df["customer_id"].astype(str).str.strip() == ""),
    "rejection_reason"
] += "Missing customer ID; "

# Step 4: Check invalid quantities
df.loc[
    df["quantity"] <= 0,
    "rejection_reason"
] += "Invalid quantity; "

# Step 5: Check invalid prices
df.loc[
    df["price"] <= 0,
    "rejection_reason"
] += "Invalid price; "

# Step 6: Check duplicate order IDs
duplicate_mask = df.duplicated(subset=["order_id"], keep="first")

df.loc[
    duplicate_mask,
    "rejection_reason"
] += "Duplicate order ID; "

# Step 7: Separate valid and rejected records
valid_data = df[df["rejection_reason"] == ""].copy()

rejected_data = df[df["rejection_reason"] != ""].copy()

# Step 8: Calculate revenue for valid records
valid_data["total_amount"] = (
    valid_data["quantity"] * valid_data["price"]
)

# Step 9: Remove rejection reason from valid records
valid_data = valid_data.drop(columns=["rejection_reason"])

# Step 10: Save output files
valid_data.to_csv(
    "data/processed/valid_sales.csv",
    index=False
)

rejected_data.to_csv(
    "data/processed/rejected_sales.csv",
    index=False
)

# Step 11: Display summary
print("\nData Cleaning Summary")
print("--------------------")
print("Original records:", len(df))
print("Valid records:", len(valid_data))
print("Rejected records:", len(rejected_data))

print("\nRejection Details:")
print(rejected_data[["order_id", "rejection_reason"]])

print("\nData cleaning completed successfully!")
