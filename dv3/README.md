# D-V3 · Building a Data Pipeline: Extract, Load, Transform

Module · Data Engineering Essentials · Lesson 84 of 88

*A pipeline that doubles the revenue when it runs twice, and one that said "done" while saving nothing. Fix both: extract only what's new, upsert instead of insert, rebuild only the touched days, all in one transaction, then prove the numbers match the source.*

**Video:** this lesson's video is linked from chapter D-V3 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Build an orders pipeline that is incremental, safe to rerun, and all-or-nothing, then prove it matches the source.

## Before you start

**Builds on:** D-V2 (SQL), P3-V6 (idempotency), P4-V4 (exporting everything once)

**Before you start:** Lab folder `dv3`. Time: about 3–4 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`env.example.sh`](env.example.sh)
- [`naive.py`](naive.py)
- [`pipeline.py`](pipeline.py)

## Steps

In your Compose lab, run `psql` through `docker compose exec` on the database container wherever the videos use `kubectl -n shop exec postgres-0 --` (see the module opener).

1. Create the `analytics` database, and set up: 
```
psql -U postgres -c 'CREATE DATABASE analytics'
python3 -m venv venv && ./venv/bin/pip install "psycopg[binary]"
cp env.example.sh env.sh && . ./env.sh
```
2. Run the first try twice, and explain what `SELECT day, sum(revenue), count(*) FROM daily_sales_naive GROUP BY day` shows: 
```
./venv/bin/python naive.py
```
3. Run the real pipeline twice, and compare what each run extracted, what was new, and what was already up to date: 
```
./venv/bin/python pipeline.py
```
4. Crash it halfway, check what happened to `raw_orders`, `daily_sales`, and the watermark, then rerun it without the variable: 
```
FAIL_BEFORE_TRANSFORM=1 ./venv/bin/python pipeline.py
```
5. Prove it: compare today's `daily_sales` row with the same numbers from the source, up to the watermark. Then write down why it extracts with a 10-minute overlap, and what would break with none.

## You're done when

- [ ] Two runs of the pipeline give the same `daily_sales`.
- [ ] After the crash, nothing was half done, and a rerun finished the job.
- [ ] Today's row matches the source, up to the watermark.

## If it doesn't work

- **The pipeline prints "done" but saves nothing.** psycopg 3 opens a transaction on the first statement, so `with conn.transaction()` became a savepoint inside it, and closing the connection rolled it all back. Connect with `autocommit=True`.
- **`COPY` fails on `memoryview` chunks.** psycopg's `COPY` returns `memoryview` chunks; convert each with `bytes(chunk)`.

## About this kit

Moves the shop's orders into an `analytics` database and builds a `daily_sales` table from them.

```bash
kubectl -n shop exec postgres-0 -- psql -U postgres -c 'CREATE DATABASE analytics'
python3 -m venv venv && ./venv/bin/pip install "psycopg[binary]"
cp env.example.sh env.sh   # fill in the password and the postgres service IP
. ./env.sh
./venv/bin/python naive.py      # run it twice, then look at daily_sales_naive
./venv/bin/python pipeline.py   # run it, run it again, then with FAIL_BEFORE_TRANSFORM=1
```

| File | What it is |
|---|---|
| `naive.py` | the first attempt: extract, sum in Python, insert. Not safe to rerun |
| `pipeline.py` | incremental and idempotent: watermark with overlap, upsert, rebuild the touched days, one transaction |
| `env.example.sh` | connection settings to copy and fill in |
| `WORKSHEET.md` | the task |

The password is in the `shop-db` secret: `kubectl -n shop get secret shop-db -o jsonpath='{.data.password}' | base64 -d`. Keep `env.sh` out of Git.

These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← dv2](../dv2/) · [All lessons](../README.md) · [dv4 →](../dv4/)
