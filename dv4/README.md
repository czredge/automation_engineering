# D-V4 · Storage and File Formats

**Module: Data Engineering Essentials** · Lesson 85 of 88

> The same day of orders as CSV, JSON and Parquet: 1.7 MB, 3.0 MB and 168 KB. Land every day in object storage, one folder per date, then query two months of orders in a fifth of a second with DuckDB, after a time-zone mistake splits one day in two.

## Goal

Use object storage as a landing zone, compare CSV, JSON and Parquet for size and types, keep everything in UTC, partition files by date and replace them idempotently, and query the lake with DuckDB.

## Before you start

- **Builds on:** D-V3 (the pipeline), D-V1 (landing)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Land every day of orders in object storage as Parquet, partitioned by date in UTC, then query the lake.**

Export one day in three formats and compare them. Check the column types, and check the time zone. Land every day as Parquet, one folder per date, in UTC. Then query the lake, and see how much faster it is when you filter on the date.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `duck.py`, `env.example.sh`, `lakeconf.py`, `land.py`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

Run the object storage as a container in your Compose lab, as the module opener describes; the landing script only needs its address and credentials. Sizes depend on the data: these orders have few distinct values per column, which Parquet compresses especially well. Timings are from one small lab machine with the storage on the same host; over a network they are higher, but the difference between reading one partition and all of them stays.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← D-V3](../dv3/) · [All lessons](../README.md) · [D-V5 →](../dv5/)
