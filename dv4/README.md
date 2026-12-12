# D-V4 · Storage and File Formats

Module · Data Engineering Essentials · Lesson 85 of 88

*The same day of orders as CSV, JSON and Parquet: 1.7 MB, 3.0 MB and 168 KB. Land every day in object storage, one folder per date, then query two months of orders in a fifth of a second with DuckDB, after a time-zone mistake splits one day in two.*

**Video:** this lesson's video is linked from chapter D-V4 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Land every day of orders in object storage as Parquet, partitioned by date in UTC, then query the lake.

## Before you start

**Builds on:** D-V3 (the pipeline), D-V1 (landing)

**Before you start:** Lab folder `dv4`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`duck.py`](duck.py)
- [`env.example.sh`](env.example.sh)
- [`lakeconf.py`](lakeconf.py)
- [`land.py`](land.py)

## Steps

In your Compose lab, run `psql` through `docker compose exec` on the database container wherever the videos use `kubectl -n shop exec postgres-0 --` (see the module opener).

1. Set up: 
```
python3 -m venv venv && ./venv/bin/pip install duckdb pyarrow "psycopg[binary]"
cp env.example.sh env.sh && . ./env.sh
alias duck='./venv/bin/python duck.py'
```
2. Export one day of orders as CSV, convert it to JSON and Parquet, and write down the three sizes: 
```
psql -U postgres -c "\copy (SELECT id, total, status, created FROM orders WHERE created >= '2026-11-26' AND created < '2026-11-27') TO STDOUT WITH (FORMAT csv, HEADER)" > orders-day.csv
duck "COPY (FROM 'orders-day.csv') TO 'orders-day.json' (FORMAT json)"
duck "COPY (FROM 'orders-day.csv') TO 'orders-day.parquet' (FORMAT parquet)"
ls -lh orders-day.*
```
3. Run `DESCRIBE` on the CSV and on the Parquet file, and note which stores its column types. Then group the day by `created::date` in local time and in UTC, and note what changes.
4. Land every day, one folder per date, then query the lake, with and without a filter on the date: 
```
./venv/bin/python land.py <first-day> <last-day>
duck "SELECT date, count(*), sum(total) FROM read_parquet('s3://lake/raw/orders/*/*.parquet', hive_partitioning = true) GROUP BY date ORDER BY date DESC LIMIT 3"
```

## You're done when

- [ ] You've compared the three formats' sizes and column types.
- [ ] Every day is landed as Parquet, one folder per date, in UTC.
- [ ] You've queried the lake, and seen the difference a date filter makes.

## If it doesn't work

- **One day splits into two.** Your session is in local time. `lakeconf.py` sets `TimeZone = 'UTC'`; partitions should use UTC.
- **DuckDB can't download its S3 extension.** Install the `duckdb-extension-httpfs` package from PyPI, with a matching DuckDB version; `lakeconf.py` loads it from there.

## About this kit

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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← dv3](../dv3/) · [All lessons](../README.md) · [dv5 →](../dv5/)
