# D-V3 · Building a Data Pipeline: Extract, Load, Transform

Module · Data Engineering Essentials · lesson 84 of 88

*A pipeline that doubles the revenue when it runs twice, and one that said "done" while saving nothing. Fix both: extract only what's new, upsert instead of insert, rebuild only the touched days, all in one transaction, then prove the numbers match the source.*

**Book:** *Automation Engineering*, chapter D-V3. The chapter explains the lesson and links to its video.

## Goal

Choose ELT over ETL, make a pipeline incremental with a watermark and an overlap, idempotent with upserts and targeted rebuilds, and atomic with one transaction; then crash it on purpose and prove the result matches the source.

## Before you start

- **Builds on:** D-V2 (SQL), P3-V6 (idempotency), P4-V4 (exporting everything once).
- **Time:** about 3–4 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `env.sh`
- `naive.py`
- `pipeline.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Build an orders pipeline that is incremental, safe to rerun, and all-or-nothing, then prove it matches the source.**

Run the first try twice and explain the numbers. Then run the real pipeline twice, and compare what each run did. Crash it halfway, check that nothing is half done, and rerun it. Then prove that the report matches the source.

## Lab walkthrough

The full log, including the failed runs, is in `runs.log`. On screen, `$ python` is the lab's virtual environment's Python with `env.sh` sourced, and `$ ... psql` is the database client; in your Compose lab, use `docker compose exec` on the database container. The shop keeps taking orders, so counts grow between runs. The overlap of ten minutes is generous for this shop; size yours from your longest transaction.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
