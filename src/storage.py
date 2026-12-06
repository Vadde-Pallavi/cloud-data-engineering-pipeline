
import shutil
from pathlib import Path

# Project base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Source files
RAW_FILE = BASE_DIR / "data" / "raw" / "sales.csv"
PROCESSED_FILE = BASE_DIR / "data" / "processed" / "cleaned_sales.csv"

# Local data lake folders
RAW_LAKE = BASE_DIR / "lake" / "raw"
PROCESSED_LAKE = BASE_DIR / "lake" / "processed"

# Copy raw data to lake
shutil.copy(RAW_FILE, RAW_LAKE / "sales.csv")

# Copy processed data to lake
shutil.copy(PROCESSED_FILE, PROCESSED_LAKE / "cleaned_sales.csv")

print("Raw data stored in lake successfully!")
print("Processed data stored in lake successfully!")
