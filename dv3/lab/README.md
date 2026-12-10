# Lab: building a data pipeline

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
