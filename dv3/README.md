# D-V3 · Building a Data Pipeline: Extract, Load, Transform

**Module: Data Engineering Essentials** · Lesson 84 of 88

> A pipeline that doubles the revenue when it runs twice, and one that said "done" while saving nothing. Fix both: extract only what's new, upsert instead of insert, rebuild only the touched days, all in one transaction, then prove the numbers match the source.

## Goal

Choose ELT over ETL, make a pipeline incremental with a watermark and an overlap, idempotent with upserts and targeted rebuilds, and atomic with one transaction; then crash it on purpose and prove the result matches the source.

## Before you start

- **Builds on:** D-V2 (SQL), P3-V6 (idempotency), P4-V4 (exporting everything once)
- **Time:** about 3–4 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Build an orders pipeline that is incremental, safe to rerun, and all-or-nothing, then prove it matches the source.**

Run the first try twice and explain the numbers. Then run the real pipeline twice, and compare what each run did. Crash it halfway, check that nothing is half done, and rerun it. Then prove that the report matches the source.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `env.example.sh`, `naive.py`, `pipeline.py`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

On screen, `$ python` is the lab's virtual environment's Python with `env.sh` sourced, and `$ ... psql` is the database client; in your Compose lab, use `docker compose exec` on the database container. The shop keeps taking orders, so counts grow between runs. The overlap of ten minutes is generous for this shop; size yours from your longest transaction.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← D-V2](../dv2/) · [All lessons](../README.md) · [D-V4 →](../dv4/)
