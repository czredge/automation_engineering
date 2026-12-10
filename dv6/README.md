# D-V6 · Running Pipelines in Production

**Module: Data Engineering Essentials** · Lesson 87 of 88

> Put the orders pipeline on a schedule: no overlapping runs, retries, a history of every run, backfills, and alerts measured from the data itself. On its first run the storage is down and all three retries fail; later, a stopped schedule pages nobody, until the data gets old.

## Goal

Schedule a pipeline in UTC with no overlapping runs and limited retries, keep a run history of its own, backfill past days safely, and alert on the age of the data rather than on job errors.

## Before you start

- **Builds on:** D-V3 to D-V5 (the pipeline steps), P3-V5 (timers), P6-V5 (alerting on silence)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Run the pipeline on a schedule with retries and a run history, backfill a week, and alert when the data gets stale.**

Deploy it on a schedule, and run it once by hand. Break the storage, watch the retries, and fix it. Backfill a week, and read the run history. Then stop the schedule, and wait for the freshness alert. Follow the runbook to catch up.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `image/`, `k8s/`, `orders-pipeline.md`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

The video's Kubernetes details (a team label required on the new namespace, an image pinned by digest, and a Prometheus reload after adding rules) come from the Platform Engineering lab and don't apply to a Compose lab. If you don't run Prometheus, use the monitor from P6-V5: send it the data's age from the pipeline, and add a rule for "data older than 40 minutes". To stop the schedule, stop the timer; to catch up, start the service once by hand.

A dedicated scheduler such as Airflow, Dagster or Prefect adds dependencies between tasks, a user interface and per-task retries; the ideas here (idempotent steps, run history, backfills and freshness alerts) carry over unchanged.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← D-V5](../dv5/) · [All lessons](../README.md) · [D-V7 →](../dv7/)
