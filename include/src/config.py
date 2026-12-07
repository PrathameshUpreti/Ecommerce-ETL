import os
from pathlib import Path


INCLUDE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = INCLUDE_DIR / "data"
SQL_DIR = INCLUDE_DIR / "sql"

#===========API============#

API_BASE="https://fakestoreapi.com"

ENDPOINTS={
    "products":"/products",
    "users":"/users",
    "carts":"/carts"
}

#===========SNOWFLAKE============#

Snowflake_config={
    "account":os.getenv("SNOWFLAKE_ACCOUNT"),
    "user": os.getenv("SNOWFLAKE_USER"),
    "password": os.getenv("SNOWFLAKE_PASSWORD"),
    "warehouse": os.getenv("SNOWFLAKE_WAREHOUSE", "ETL_WH"),
    "database": os.getenv("SNOWFLAKE_DATABASE", "ETL_DB"),
    "schema": os.getenv("SNOWFLAKE_SCHEMA", "RAW")

}


def validate_config():

    missing = [k for k in ("account", "user", "password") if not Snowflake_config[k]]

    if missing:
        raise ValueError(f"Missing Snowflake setting(s): {', '.join(missing)}")