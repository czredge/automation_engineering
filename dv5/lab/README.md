# Lab: data quality and contracts

Checks one day of landed orders (from the storage lesson's `land.py`) against a written contract. Good rows go to `s3://lake/clean/orders/`, bad rows to `s3://lake/quarantine/orders/` with the reason.

```bash
. ./env.sh                                   # same settings as the storage lab
./venv/bin/python checks.py 2026-11-26        # PASS or FAIL, exit code 0 or 1

# add some bad rows to the source, land the day again, check again
kubectl -n shop exec postgres-0 -- psql -U postgres -c "INSERT INTO orders (id, total, status) VALUES ('test-neg', -12, 'paid'), ('test-refund', 20, 'refunded')"
./venv/bin/python ../storage/land.py $(date -u +%F) && ./venv/bin/python checks.py $(date -u +%F)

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
