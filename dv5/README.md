# D-V5 · Data Quality and Contracts

Module · Data Engineering Essentials · lesson 86 of 88

*Write down what the orders data must look like, check every day against it, and send bad rows to quarantine instead of the report. On its first run, the contract catches the landing script itself, which had guessed two column types wrong.*

**Book:** *Automation Engineering*, chapter D-V5. The chapter explains the lesson and links to its video.

## Goal

Recognize the ways data goes bad, write a data contract with schema, row and dataset rules, quarantine bad rows with reasons, record known gaps, and decide who is told when a check fails.

## Before you start

- **Builds on:** D-V4 (landing), P4-V3 (schemas), P3-V4 (refusing bad output).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `checks.py`
- `land.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Write a contract for the orders data, and enforce it.**

Agree the schema and rules with the source owner, and check every landed day. Add bad rows on purpose, and find them in quarantine, with their reasons. Then write down the known gaps, and who to tell when a check fails.

## Lab walkthrough

The full log is in `runs.log`. In your Compose lab, add the test rows through `docker compose exec` on the database container, and delete them from the source afterwards, as the lesson did. A note about a "new column `date`" came from DuckDB treating the `date=` folder as a column; `checks.py` now reads the file with `hive_partitioning = false`.

Tools such as dbt tests, Great Expectations or Soda do the same job at larger scale; the contract and the habits are the same.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
