import os

# API Endpoints
API_BASE_URL = "https://api.escuelajs.co/api/v1"
API_ENDPOINTS = {
    "categories": f"{API_BASE_URL}/categories",
    "users": f"{API_BASE_URL}/users",
    "products": f"{API_BASE_URL}/products"
}

# Output Directories
DATA_DIR = "data"
JSON_DIR = os.path.join(DATA_DIR, "json")
CSV_DIR = os.path.join(DATA_DIR, "csv")
XML_DIR = os.path.join(DATA_DIR, "xml")
PARQUET_DIR = os.path.join(DATA_DIR, "parquet")

# Database configuration
DB_HOST = os.environ.get("ORACLE_HOST", "localhost")
DB_PORT = os.environ.get("ORACLE_PORT", "1521")
DB_SERVICE_NAME = os.environ.get("ORACLE_SERVICE_NAME", "XEPDB1")
DB_USER = os.environ.get("ORACLE_USER", "sys")
DB_PASSWORD = os.environ.get("ORACLE_PASSWORD", "password")
