# Lab: SQL for engineers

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
