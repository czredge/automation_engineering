# D-V2 · SQL for Engineers

Module · Data Engineering Essentials · Lesson 83 of 88

*Joins, aggregates and window functions on a real two-million-row orders table, including the join that quietly doubles your revenue, the inner join that drops most of your orders, and an index that takes a query from 227 milliseconds to under one.*

**Video:** this lesson's video is linked from chapter D-V2 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Answer three business questions with SQL, check each answer, then make the slow one fast with one index.

## Before you start

**Builds on:** D-V1 (the shop's data), P1-V9 (SQL basics)

**Before you start:** Lab folder `dv2` (every query is in `queries.sql`). Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`queries.sql`](queries.sql)

## Steps

In your Compose lab, run `psql` through `docker compose exec` on the database container wherever the videos use `kubectl -n shop exec postgres-0 --` (see the module opener).

1. Revenue per product for paid orders. Check your total against `sum(total)` on `orders` for the same orders, and explain any difference. Before each join, decide which shaded area of the diagram you want, and predict roughly how many rows it should return.
2. Join orders to their lines and sum `orders.total`, then compare with the sum at the order level. Explain the difference in one sentence.
3. For each of the last seven days: revenue, the change from the day before, and a running total. Find the day that looks wrong, and say why.
4. Find the 20 latest failed payments, run it with `EXPLAIN ANALYZE`, and note the scan type and the time.
5. Add one index that makes it fast, without blocking writes. Note the new plan, the new time, and the index size, and what every insert into `orders` now costs. Drop the practice index when you're done. 
```
CREATE INDEX CONCURRENTLY orders_status_created ON orders (status, created);
DROP INDEX CONCURRENTLY orders_status_created;
```

## You're done when

- [ ] Each answer is checked, and you've counted what every join drops or repeats.
- [ ] You've found the day that looks wrong in the daily revenue.
- [ ] One index made the slow query fast, and you've written down what it costs.

## If it doesn't work

- **Your totals don't match the order-level sum.** A join to order lines repeats each order once per line. Sum at the order level, or count what the join repeats.
- **Counts change between queries.** The shop keeps taking orders. Small differences are expected.

## About this kit

Uses the lab shop's PostgreSQL database (`products`, `orders`, `order_items`). Run the queries in `queries.sql` one at a time:

```bash
kubectl -n shop exec -it postgres-0 -- psql -U postgres
```

| File | What it is |
|---|---|
| `queries.sql` | the joins, aggregates, window functions and EXPLAIN runs from the video, in order |
| `WORKSHEET.md` | the task: answer three questions with SQL, then make the slow one fast |

Creating an index on a busy table: use `CREATE INDEX CONCURRENTLY`, which doesn't block writes while it builds. Drop practice indexes when you're done: `DROP INDEX CONCURRENTLY orders_status_created;`

These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← dv1](../dv1/) · [All lessons](../README.md) · [dv3 →](../dv3/)
