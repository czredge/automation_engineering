# D-V7 · Module Project: Source to Report

**Module: Data Engineering Essentials** · Lesson 88 of 88

> Put the whole module together: land, check, transform and serve the shop's orders on a schedule, then prove it with a verify script. Its first run fails three checks, and the report's first draft shows a "drop" that isn't real.

## Goal

Assemble a complete pipeline from application database to served report, use a verify script to find what's missing, label incomplete data honestly, backfill, and prove that reruns change nothing.

## Before you start

- **Builds on:** All of the module
- **Time:** about 8–12 hours
- Work inside your practice lab VM (P1-V4).

## Your project

**Build the full pipeline from the application database to a served daily report, and prove it with the verify script.**

Run it on a schedule, with a run history and alerts. Pass every verify check, and prove that rerunning a day changes nothing. Then break one thing on purpose, and show where you found out. Hand in the flow drawing, the contract, the verify output, and one paragraph: what fails first at ten times the data?

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `backfill-all.yaml`, `PROJECT.md`, `README.md`, `report.py`, `verify-data-module.sh`.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← D-V6](../dv6/) · [All lessons](../README.md)
