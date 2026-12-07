# Ecommerce ETL

This Astro/Airflow project extracts products, users, and carts from Fake Store
API, writes the raw data to Snowflake, and merges the latest records into the
`CLEAN` schema. The `ecommerce_etl` DAG runs daily. User password fields are
intentionally excluded from the warehouse.

## Configure Snowflake

Provide these environment variables to the Airflow runtime:

- `SNOWFLAKE_ACCOUNT`
- `SNOWFLAKE_USER`
- `SNOWFLAKE_PASSWORD`
- `SNOWFLAKE_WAREHOUSE` (defaults to `ETL_WH`)
- `SNOWFLAKE_DATABASE` (defaults to `ETL_DB`)
- `SNOWFLAKE_SCHEMA` (defaults to `RAW`)

The database must already exist. The DAG creates the `RAW` and `CLEAN` schemas
and their tables, so the Snowflake role needs permission to create schemas and
tables, load data, and run merges. Do not commit credentials.

## Run locally

Install the [Astro CLI](https://www.astronomer.io/docs/astro/cli/install-cli),
set the environment variables above, and start Airflow:

```shell
astro dev start
```

In the Airflow UI at <http://localhost:8080>, enable `ecommerce_etl`. The
extract task needs outbound access to `fakestoreapi.com`.

The `test.py` script is a separate Snowflake connectivity check; it reads a
local `.env` file and is not part of the DAG.
