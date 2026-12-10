# Lab: How data systems fit together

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
