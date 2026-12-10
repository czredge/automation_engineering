# D-V1 · How Data Systems Fit Together

**Module: Data Engineering Essentials** · Lesson 82 of 88

> Every app writes data, and someone always wants a report from it. See why running reports on the app's own database hurts, what a pipeline is made of, and where batch and streaming fit, using a real shop database with two million orders.

## Goal

Explain why reports shouldn't run on an application's database, describe the four parts of a pipeline, choose between batch and streaming, and name an owner for each step.

## Before you start

- **Builds on:** P1-V9 (applications and databases), P2-V2 (Python reports)
- **Time:** about 2 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Draw the data flow for the lab app, from the orders table to a daily sales report.**

List the application's tables, then time a report query on the application database and compare it with a normal request. Draw the four parts, from the orders table to a daily sales report, and write down who owns each step and how often it runs.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `data-flow-template.md`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

The two million older orders were loaded into the lab earlier as a fictional "history import", without order items, while today's orders come from the running shop; that gap returns in D-V5. Query timings depend on the machine and on what is cached: the same report took between about 470 and 710 ms in the lab. In your Compose lab, run the queries with `docker compose exec` on the database container, as the module opener explains.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← Capstone](../capstone/) · [All lessons](../README.md) · [D-V2 →](../dv2/)
