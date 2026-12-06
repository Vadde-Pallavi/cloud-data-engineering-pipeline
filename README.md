
# Cloud Data Engineering Pipeline

## Project Overview
This project implements an end-to-end cloud-style data engineering pipeline using Python, Pandas, SQL, SQLite, and Streamlit. It demonstrates data ingestion, transformation, validation, cleaning, storage, analytics, and dashboard reporting.

## Objectives
- Automate data processing workflows
- Identify and handle invalid and duplicate records
- Store raw and processed data in a structured data lake
- Load processed data into a relational database
- Generate SQL-based sales analytics
- Visualize business insights through an interactive dashboard

## Technologies Used
- Python
- Pandas
- NumPy
- SQL
- SQLite
- Streamlit
- CSV
- Git and GitHub

## Project Features
- Raw sales data ingestion
- Data cleaning and transformation
- Data quality validation
- Invalid record identification
- Pipeline execution and logging
- Local data lake simulation
- SQLite database loading
- Product-wise and category-wise revenue analytics
- Automated CSV report generation
- Interactive Streamlit dashboard

## Pipeline Architecture

CSV Data
    ↓
Data Transformation
    ↓
Data Validation
    ↓
Data Cleaning
    ↓
Pipeline Logging
    ↓
Local Data Lake Storage
    ↓
SQLite Database
    ↓
SQL Analytics
    ↓
Automated Reports
    ↓
Streamlit Dashboard

## Project Structure

cloud-data-engineering-pipeline/
├── data/
│   ├── raw/
│   ├── processed/
│   └── reports/
├── lake/
│   ├── raw/
│   └── processed/
├── src/
│   ├── transform.py
│   ├── validate.py
│   ├── clean_data.py
│   ├── pipeline.py
│   ├── storage.py
│   ├── main.py
│   ├── load_to_sqlite.py
│   ├── run_analytics.py
│   └── report.py
├── sql/
│   └── analytics.sql
├── dashboard/
│   └── app.py
├── logs/
├── sales.db
└── README.md

## How to Run

### 1. Clone the Repository
git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Install Dependencies
pip install pandas numpy sqlalchemy pymysql boto3 python-dotenv streamlit

### 3. Run the Data Pipeline
python src/main.py

### 4. Load Data into SQLite
python src/load_to_sqlite.py

### 5. Run SQL Analytics
python src/run_analytics.py

### 6. Generate Reports
python src/report.py

### 7. Launch Dashboard
python -m streamlit run dashboard/app.py

## Future Enhancements
- AWS S3 cloud storage integration
- AWS Glue ETL processing
- Amazon Redshift data warehouse
- Apache Spark and PySpark processing
- Automated scheduling and monitoring
- Advanced data visualization

## Author
Vadde Pallavi

