# Lab: storage and file formats

Lands the shop's orders in object storage as Parquet, one folder per day, and queries them with DuckDB.

```bash
python3 -m venv venv && ./venv/bin/pip install duckdb pyarrow "psycopg[binary]"
cp env.example.sh env.sh && . ./env.sh       # fill in your values
alias duck='./venv/bin/python duck.py'

# one day, three formats
kubectl -n shop exec postgres-0 -- psql -U postgres -c "\copy (SELECT id, total, status, created FROM orders WHERE created >= '2026-11-26' AND created < '2026-11-27') TO STDOUT WITH (FORMAT csv, HEADER)" > orders-day.csv
duck "COPY (FROM 'orders-day.csv') TO 'orders-day.json' (FORMAT json)"
duck "COPY (FROM 'orders-day.csv') TO 'orders-day.parquet' (FORMAT parquet)"
ls -lh orders-day.*

# land every day, then query the lake
./venv/bin/python land.py <first-day> <last-day>
duck "SELECT date, count(*), sum(total) FROM read_parquet('s3://lake/raw/orders/*/*.parquet', hive_partitioning = true) GROUP BY date ORDER BY date DESC LIMIT 3"
```

| File | What it is |
|---|---|
| `lakeconf.py` | opens DuckDB with S3 access, in UTC |
| `duck.py` | runs one SQL statement and prints the result (`--time` adds the time) |
| `land.py` | lands one day, or a range of days, as `s3://lake/raw/orders/date=YYYY-MM-DD/orders.parquet`; rerunning a day replaces its file |
| `WORKSHEET.md` | the task |

If DuckDB can't download its S3 extension in your lab, install the `duckdb-extension-httpfs` package from PyPI with a matching DuckDB version; `lakeconf.py` loads it from there.

These are examples for your practice lab: read them before you run them.
