# API Analysis System

An ETL pipeline that extracts data from REST APIs, transforms it into multiple formats (CSV, XML, Parquet), and loads it into an Oracle database.

## Prerequisites

- Python 3.8+
- Oracle Database (or access to one)

## Installation

1. Clone or download this repository.
2. Install the required Python packages:

```bash
pip install -r requirements.txt
```

## Configuration

Set the following environment variables to configure your Oracle Database connection:

- `ORACLE_HOST` (default: localhost)
- `ORACLE_PORT` (default: 1521)
- `ORACLE_SERVICE_NAME` (default: XEPDB1)
- `ORACLE_USER` (default: sys)
- `ORACLE_PASSWORD` (default: password)

## Usage

Run the main pipeline script:

```bash
python main.py
```

This will:
1. Fetch data from categories, users, and products APIs.
2. Save raw JSON in `data/json/`.
3. Transform JSON into CSV, XML, and Parquet formats in `data/csv/`, `data/xml/`, and `data/parquet/` respectively.
4. Create tables and load the transformed data into the configured Oracle database.
