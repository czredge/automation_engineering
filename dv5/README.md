# D-V5 · Data Quality and Contracts

Module · Data Engineering Essentials · Lesson 86 of 88

*Write down what the orders data must look like, check every day against it, and send bad rows to quarantine instead of the report. On its first run, the contract catches the landing script itself, which had guessed two column types wrong.*

**Video:** this lesson's video is linked from chapter D-V5 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Write a contract for the orders data, and enforce it.

## Before you start

**Builds on:** D-V4 (landing), P4-V3 (schemas), P3-V4 (refusing bad output)

**Before you start:** Lab folder `dv5`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`checks.py`](checks.py)
- [`lakeconf.py`](lakeconf.py)
- [`orders.contract.yaml`](orders.contract.yaml)

## Steps

In your Compose lab, run `psql` through `docker compose exec` on the database container wherever the videos use `kubectl -n shop exec postgres-0 --` (see the module opener).

1. Read the contract, and for each rule write what would go wrong in the daily sales report without it.
2. Check one landed day: good rows go to `s3://lake/clean/orders/`, bad rows to `s3://lake/quarantine/orders/` with the reason. It exits 1 on a schema or dataset failure. 
```
. ./env.sh
./venv/bin/python checks.py 2026-11-26
```
3. Add bad rows to the source on purpose, land today again, check it, and find them in quarantine with their reasons. Then delete them from the source. 
```
psql -U postgres -c "INSERT INTO orders (id, total, status) VALUES ('test-neg', -12, 'paid'), ('test-refund', 20, 'refunded')"
./venv/bin/python ../dv4/land.py $(date -u +%F) && ./venv/bin/python checks.py $(date -u +%F)
psql -U postgres -c "DELETE FROM orders WHERE id LIKE 'test-%'"
```
4. Find when `order_items` started being written, add it to the contract's `known_gaps`, and write a rule that checks it only for orders after that time.
5. Write down who you tell when a check fails, and the message you'd send the source owner about the bad rows.

## You're done when

- [ ] Every landed day is checked against the contract.
- [ ] The bad rows are in quarantine, each with its reason.
- [ ] The known gaps are in the contract, and you've written who to tell when a check fails.

## If it doesn't work

- **The schema check fails on a day landed earlier.** The CSV reader inferred the types. Cast to the contract's types when landing, and land the days again.
- **The check reports a new column called `date`.** DuckDB read the `date=` folder as a column. Read the file with `hive_partitioning = false`, as `checks.py` does.
- **An old quarantine file is still there after a clean run.** `checks.py` doesn't delete it. Clear the folder yourself.

## About this kit

Checks one day of landed orders (from the storage lesson's `land.py`) against a written contract. Good rows go to `s3://lake/clean/orders/`, bad rows to `s3://lake/quarantine/orders/` with the reason.

```bash
. ./env.sh                                   # same settings as the storage lab
./venv/bin/python checks.py 2026-11-26        # PASS or FAIL, exit code 0 or 1

# add some bad rows to the source, land the day again, check again
kubectl -n shop exec postgres-0 -- psql -U postgres -c "INSERT INTO orders (id, total, status) VALUES ('test-neg', -12, 'paid'), ('test-refund', 20, 'refunded')"
./venv/bin/python ../dv4/land.py $(date -u +%F) && ./venv/bin/python checks.py $(date -u +%F)

# clean up
kubectl -n shop exec postgres-0 -- psql -U postgres -c "DELETE FROM orders WHERE id LIKE 'test-%'"
```

| File | What it is |
|---|---|
| `orders.contract.yaml` | the contract: owners, schema, row rules, dataset rules, known gaps |
| `checks.py` | runs the contract against one day; splits clean and quarantined rows; exits 1 on a schema or dataset failure |
| `lakeconf.py` | DuckDB with S3 access, in UTC (same as the storage lab) |
| `WORKSHEET.md` | the task |

`checks.py` doesn't delete an old quarantine file when a later run finds no bad rows; clear the folder yourself, or add that as an exercise.

These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← dv4](../dv4/) · [All lessons](../README.md) · [dv6 →](../dv6/)
