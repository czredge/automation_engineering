# D-V4 · Storage and File Formats

Module · Data Engineering Essentials · lesson 85 of 88

*The same day of orders as CSV, JSON and Parquet: 1.7 MB, 3.0 MB and 168 KB. Land every day in object storage, one folder per date, then query two months of orders in a fifth of a second with DuckDB, after a time-zone mistake splits one day in two.*

**Book:** *Automation Engineering*, chapter D-V4. The chapter explains the lesson and links to its video.

## Goal

Use object storage as a landing zone, compare CSV, JSON and Parquet for size and types, keep everything in UTC, partition files by date and replace them idempotently, and query the lake with DuckDB.

## Before you start

- **Builds on:** D-V3 (the pipeline), D-V1 (landing).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `lakeconf.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Land every day of orders in object storage as Parquet, partitioned by date in UTC, then query the lake.**

Export one day in three formats and compare them. Check the column types, and check the time zone. Land every day as Parquet, one folder per date, in UTC. Then query the lake, and see how much faster it is when you filter on the date.

## Lab walkthrough

The full log is in `runs.log`. Run the object storage as a container in your Compose lab, as the module opener describes; the landing script only needs its address and credentials. Sizes depend on the data: these orders have few distinct values per column, which Parquet compresses especially well. Timings are from one small lab machine with the storage on the same host; over a network they are higher, but the difference between reading one partition and all of them stays.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
