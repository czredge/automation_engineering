# D-V5 · Data Quality and Contracts

**Module: Data Engineering Essentials** · Lesson 86 of 88

> Write down what the orders data must look like, check every day against it, and send bad rows to quarantine instead of the report. On its first run, the contract catches the landing script itself, which had guessed two column types wrong.

## Goal

Recognize the ways data goes bad, write a data contract with schema, row and dataset rules, quarantine bad rows with reasons, record known gaps, and decide who is told when a check fails.

## Before you start

- **Builds on:** D-V4 (landing), P4-V3 (schemas), P3-V4 (refusing bad output)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Write a contract for the orders data, and enforce it.**

Agree the schema and rules with the source owner, and check every landed day. Add bad rows on purpose, and find them in quarantine, with their reasons. Then write down the known gaps, and who to tell when a check fails.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `checks.py`, `lakeconf.py`, `orders.contract.yaml`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

In your Compose lab, add the test rows through `docker compose exec` on the database container, and delete them from the source afterwards, as the lesson did. A note about a "new column `date`" came from DuckDB treating the `date=` folder as a column; `checks.py` now reads the file with `hive_partitioning = false`.

Tools such as dbt tests, Great Expectations or Soda do the same job at larger scale; the contract and the habits are the same.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← D-V4](../dv4/) · [All lessons](../README.md) · [D-V6 →](../dv6/)
