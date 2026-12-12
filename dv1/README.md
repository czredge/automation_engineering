# D-V1 · How Data Systems Fit Together

Module · Data Engineering Essentials · Lesson 82 of 88

*Every app writes data, and someone always wants a report from it. See why running reports on the app's own database hurts, what a pipeline is made of, and where batch and streaming fit, using a real shop database with two million orders.*

**Video:** this lesson's video is linked from chapter D-V1 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Draw the data flow for the lab shop, from the orders table to a daily sales report.

## Before you start

**Builds on:** P1-V9 (applications and databases), P2-V2 (Python reports)

**Before you start:** Lab folder `dv1` (database in Docker Compose; see the module opener). Time: about 2 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`data-flow-template.md`](data-flow-template.md)

## Steps

In your Compose lab, run `psql` through `docker compose exec` on the database container wherever the videos use `kubectl -n shop exec postgres-0 --` (see the module opener).

1. List the shop database's tables and their row counts, and note which ones change on every request: 
```
psql -U postgres -c "SELECT count(*) FROM orders"
```
2. Time the daily-revenue query on the application database, and compare it with one checkout. Note how many rows it read and how long it took: 
```
psql -U postgres -c "EXPLAIN (ANALYZE) SELECT created::date, sum(total) FROM orders WHERE status = 'paid' GROUP BY 1"
```
3. Draw the four parts, from the orders table to a daily sales report: source, landing, transform, serve. Use `data-flow-template.md`.
4. For each step, write who owns it and how often it runs.
5. Look at the dates and statuses in `orders`, and note what looks different about the older rows, and who you'd ask.

## You're done when

- [ ] You've listed the tables with their row counts, and timed the report query against a normal request.
- [ ] Your drawing has all four parts, each with an owner and how often it runs.
- [ ] You've noted what's different about the older orders.

## If it doesn't work

- **Your timings differ from the video's.** They depend on the machine and on what's cached: the same report took between about 470 and 710 ms in the lab.

## About this kit

Uses the lab shop: its PostgreSQL database holds `products`, `orders` and `order_items`. Any app with a database works the same way.

```bash
kubectl -n shop exec postgres-0 -- psql -U postgres -c "SELECT count(*) FROM orders"
kubectl -n shop exec postgres-0 -- psql -U postgres -c "EXPLAIN (ANALYZE) SELECT created::date, sum(total) FROM orders WHERE status = 'paid' GROUP BY 1"
```

| File | What it is |
|---|---|
| `WORKSHEET.md` | the task: draw the data flow from the app's tables to a daily sales report |
| `data-flow-template.md` | a starting point for the drawing (source, landing, transform, serve) |

These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← capstone](../capstone/) · [All lessons](../README.md) · [dv2 →](../dv2/)
