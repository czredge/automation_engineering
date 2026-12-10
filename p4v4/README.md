# P4-V4 · Pagination, Rate Limits and Reliability

Stage 4 · APIs and Integration · lesson 43 of 88

*Export every ticket from a help desk API. The first try quietly gets 50 of 491. The second gets rate limited at ticket 58. The third follows every page, waits as long as the API asks, retries server errors and timeouts with backoff, and proves nothing was missed or repeated.*

**Book:** *Automation Engineering*, chapter P4-V4. The chapter explains the lesson and links to its video.

## Goal

Follow cursor pagination to the end, avoid unnecessary requests, honor `Retry-After` on 429, retry 5xx errors and timeouts with exponential backoff and jitter, set timeouts on every call, and prove an export is complete.

## Before you start

- **Builds on:** P4-V1, P4-V2 (the help desk API and tokens), P3-V6 (retries).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `seed_history.py`
- `export_v1.py`
- `export_v2.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Export every ticket through a paginated, rate-limited API without missing or repeating one.**

Follow every page with the cursor, make as few requests as you can, and wait when the API tells you to. Break the API on purpose, first with errors, then with slowness: your export should retry and finish. Then prove it: no gaps, no repeats, the right total.

## Lab walkthrough

The lesson used Python 3.13 with `requests`; the full log is in `runs.log`. The 480 older tickets were loaded straight into the lab database with `seed_history.py` as lab setup, so run it first if your help desk has only a handful of tickets. The fault switch from P3-V6 can inject 503 errors and slow responses; its README lists the settings.

A good proof is three numbers and one check: rows written, unique ids, the source's total, and an empty list of missing ids. Run the export twice and compare the files to show it is repeatable.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
