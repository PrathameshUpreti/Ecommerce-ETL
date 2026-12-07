from datetime import datetime, timedelta

import snowflake.connector
from airflow.decorators import dag, task

from include.src.config import SQL_DIR, Snowflake_config, validate_config
from include.src.extract import extract_data
from include.src.load import load_raw
from include.src.transform import (
    transform_carts,
    transform_products,
    transform_users,
)

default_args = {"retries": 2, "retry_delay": timedelta(minutes=2)}


@dag(
    dag_id="ecommerce_etl",
    start_date=datetime(2026, 12, 6),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    tags=["etl"],
)
def ecommerce_etl():
    
    @task
    def create_tables():
        validate_config()
        con = snowflake.connector.connect(**Snowflake_config)
        try:
            sql = (SQL_DIR / "create_table.sql").read_text(encoding="utf-8")
            con.execute_string(sql)
        finally:
            con.close()

    @task
    def extract_products():
        return extract_data("products")

    @task
    def extract_users():
        return extract_data("users")

    @task
    def extract_carts():
        return extract_data("carts")

    @task
    def transform_and_load_products(path: str):
        df = transform_products(path)
        load_raw(df, "PRODUCTS")

    @task
    def transform_and_load_users(path: str):
        df = transform_users(path)
        load_raw(df, "USERS")

    @task
    def transform_and_load_carts(path: str):
        df = transform_carts(path)
        load_raw(df, "CARTS")

    @task
    def merge_clean():
        validate_config()
        con = snowflake.connector.connect(**Snowflake_config)
        try:
            sql = (SQL_DIR / "transform.sql").read_text(encoding="utf-8")
            con.execute_string(sql)
        finally:
            con.close()

    tables_created = create_tables()

    product_path = extract_products()
    user_path = extract_users()
    cart_path = extract_carts()
    tables_created >> product_path
    tables_created >> user_path
    tables_created >> cart_path

    products_loaded = transform_and_load_products(product_path)
    users_loaded = transform_and_load_users(user_path)
    carts_loaded = transform_and_load_carts(cart_path)
    clean_task = merge_clean()
    products_loaded >> clean_task
    users_loaded >> clean_task
    carts_loaded >> clean_task


ecommerce_etl()



        

    