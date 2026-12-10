# P4-V4 · Pagination, Rate Limits and Reliability

**Stage 4: APIs and Integration** · Lesson 43 of 88

> Export every ticket from a help desk API. The first try quietly gets 50 of 491. The second gets rate limited at ticket 58. The third follows every page, waits as long as the API asks, retries server errors and timeouts with backoff, and proves nothing was missed or repeated.

## Goal

Follow cursor pagination to the end, avoid unnecessary requests, honor `Retry-After` on 429, retry 5xx errors and timeouts with exponential backoff and jitter, set timeouts on every call, and prove an export is complete.

## Before you start

- **Builds on:** P4-V1, P4-V2 (the help desk API and tokens), P3-V6 (retries)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Export every ticket through a paginated, rate-limited API without missing or repeating one.**

Follow every page with the cursor, make as few requests as you can, and wait when the API tells you to. Break the API on purpose, first with errors, then with slowness: your export should retry and finish. Then prove it: no gaps, no repeats, the right total.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `check.py`, `export.py`, `export_v1.py`, `export_v2.py`, `larkfield.py`, `README.md`, `seed_history.py`, `WORKSHEET.md`.

## Lab walkthrough

The lesson used Python 3.13 with `requests`. The 480 older tickets were loaded straight into the lab database with `seed_history.py` as lab setup, so run it first if your help desk has only a handful of tickets. The fault switch from P3-V6 can inject 503 errors and slow responses; its README lists the settings.

A good proof is three numbers and one check: rows written, unique ids, the source's total, and an empty list of missing ids. Run the export twice and compare the files to show it is repeatable.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P4-V3](../p4v3/) · [All lessons](../README.md) · [P4-V5 →](../p4v5/)
