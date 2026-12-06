import pandas as pd

df = pd.read_csv("data/raw/sales.csv")

print("Total records:", len(df))

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate orders
print("\nDuplicate orders:")
print(df["order_id"].duplicated().sum())

# Check invalid quantities
print("\nInvalid quantities:")
print((df["quantity"] <= 0).sum())

# Check invalid prices
print("\nInvalid prices:")
print((df["price"] <= 0).sum())

print("\nData quality validation completed!")