# Module project: source to report

Put the whole module together: the shop's orders, from the app database to a daily sales report that's on time, checked, and correct.

```
app database ──► land (raw, Parquet, date=) ──► check (contract) ──► clean / quarantine
                                                         │
                                  analytics.daily_sales ◄┴► report.py ──► s3://lake/reports/daily_sales.csv
       every 15 minutes as a CronJob · run history in pipeline_runs · alerts on data age and failures
```

| File | What it is |
|---|---|
| `PROJECT.md` | the brief and what to hand in |
| `report.py` | the serve step: daily revenue, change from the day before, today marked incomplete |
| `verify-data-module.sh` | checks the whole thing: schedule, last run, lake, contract, numbers, report, alerts |

Everything else comes from the earlier lessons' lab kits: `land.py`, `lakeconf.py`, `checks.py`, `orders.contract.yaml`, `pipeline.py`, `run.py`, `exporter.py`, the Kubernetes files and the alert rules.

```bash
./verify-data-module.sh        # run it first: it tells you what's missing
```

These are examples for your practice lab: read them before you run them.
