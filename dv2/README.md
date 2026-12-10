# D-V2 · SQL for Engineers

Module · Data Engineering Essentials · lesson 83 of 88

*Joins, aggregates and window functions on a real two-million-row orders table, including the join that quietly doubles your revenue, the inner join that drops most of your orders, and an index that takes a query from 227 milliseconds to under one.*

**Book:** *Automation Engineering*, chapter D-V2. The chapter explains the lesson and links to its video.

## Goal

Join and aggregate correctly, avoid double counting after joins, count what inner joins drop, use window functions for changes and running totals, read a query plan, and add an index while knowing its cost.

## Before you start

- **Builds on:** D-V1 (the shop's data), P1-V9 (SQL basics).
- **Time:** about 3 hours.
- **Needs:** every query is in `lab/queries.sql`.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Answer three business questions with SQL, check each answer, then make the slow one fast with one index.**

Find revenue per product, checked against the orders, and count what every join drops or repeats. Find daily revenue with the change and a running total, and the day that looks wrong. Then take the slowest query, read its plan, and make it fast with one index. Write down what it costs.

## Lab walkthrough

Before you run each join, decide which shaded area of the diagram you want, and predict roughly how many rows it should return; then compare. The full log is in `runs.log`. In the videos, `... psql -c` stands for `kubectl -n shop exec postgres-0 -- psql -U postgres -c`; in your Compose lab, use `docker compose exec` on the database container. Counts move slightly between queries, because the shop keeps taking orders.

The lesson uses a status filter because no existing index covered it; a query on one day's orders was already fast, through PostgreSQL 18's skip scan of the existing (total, created) index.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
