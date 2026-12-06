
import pandas as pd
import logging
import os

# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

try:
    logging.info("Pipeline started")

    # Extract
    df = pd.read_csv("data/raw/sales.csv")
    logging.info(f"Extracted {len(df)} records")

    # Transform
    df = df.drop_duplicates()
    df = df.dropna()

    df["order_date"] = pd.to_datetime(df["order_date"])
    df["total_amount"] = df["quantity"] * df["price"]

    logging.info("Data transformation completed")

    # Load
    df.to_csv("data/processed/pipeline_output.csv", index=False)
    logging.info("Processed data saved successfully")

    logging.info("Pipeline completed successfully")

    print("Pipeline executed successfully!")
    print("Records processed:", len(df))

except Exception as e:
    logging.error(f"Pipeline failed: {e}")
    print("Pipeline failed. Check logs/pipeline.log")
