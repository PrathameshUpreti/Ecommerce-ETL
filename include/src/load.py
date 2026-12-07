import snowflake.connector

from snowflake.connector.pandas_tools import write_pandas

from .config import Snowflake_config, validate_config


def load_raw(df, table: str) -> None:
    validate_config()

    con = snowflake.connector.connect(**Snowflake_config)

    try:
        success, _, _, _ = write_pandas(
            con,
            df,
            table,
            database=Snowflake_config["database"],
            schema="RAW",
            auto_create_table=False,
            quote_identifiers=False

        )
        if not success:
            raise RuntimeError(f"Snowflake failed to load table {table}")
    finally:
        con.close()