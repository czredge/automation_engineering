# D-V7 · Module Project: Source to Report

Module · Data Engineering Essentials · Lesson 88 of 88

*Put the whole module together: land, check, transform and serve the shop's orders on a schedule, then prove it with a verify script. Its first run fails three checks, and the report's first draft shows a "drop" that isn't real.*

**Video:** this lesson's video is linked from chapter D-V7 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Build the full pipeline from the application database to a served daily report, and prove it with the verify script.

## Before you start

**Builds on:** All of the module

**Before you start:** Lab folder `dv7` (includes the verify script). Time: about 8–12 hours.

## Files

This folder holds:

- [`PROJECT.md`](PROJECT.md)
- [`backfill-all.yaml`](backfill-all.yaml)
- [`report.py`](report.py)
- [`verify-data-module.sh`](verify-data-module.sh)

## Steps

1. Run the verify script first: it tells you what's missing. 
```
./verify-data-module.sh
```
2. Build it: land every day as Parquet in UTC; check every day against the contract, with bad rows to quarantine; load `daily_sales` incrementally and idempotently; and serve the report (the last 14 days, the change from the day before, today marked incomplete).
3. Run it every 15 minutes with a run history, and alert when the data is older than two runs or when runs keep failing, with a link to the runbook.
4. Prove it: every verify check passes, yesterday's numbers in the report match the application database exactly, and rerunning a past day changes nothing.
5. Break one thing on purpose (a bad row, a stopped schedule, or unreachable storage), and show where you found out.
6. Hand in the data flow drawing with an owner for each step, the contract with its known gaps, the verify output, and one paragraph: what would fail first if the orders grew ten times?

## You're done when

- [ ] `verify-data-module.sh` passes every line.
- [ ] Yesterday's numbers match the source, and rerunning a past day changes nothing.
- [ ] You've shown where you found out about the thing you broke.

## If it doesn't work

- **The report shows a big drop for today.** It compares today's partial day with full days. Mark today incomplete, as `report.py` does.
- **Rerunning an old day doesn't update its `built_at` time.** That's expected: `daily_sales` is built from the watermark, so the old row stays as it was.

## About this kit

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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← dv6](../dv6/) · [All lessons](../README.md)
