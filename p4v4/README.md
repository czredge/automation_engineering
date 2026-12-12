# P4-V4 · Pagination, Rate Limits and Reliability

Stage 4 · Apis and Integration · Lesson 43 of 88

*Export every ticket from a help desk API. The first try quietly gets 50 of 491. The second gets rate limited at ticket 58. The third follows every page, waits as long as the API asks, retries server errors and timeouts with backoff, and proves nothing was missed or repeated.*

**Video:** this lesson's video is linked from chapter P4-V4 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Export every ticket through a paginated, rate-limited API, without missing or repeating one.

## Before you start

**Builds on:** P4-V1, P4-V2 (the help desk API and tokens), P3-V6 (retries)

**Before you start:** Lab folder `p4v4`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`check.py`](check.py)
- [`export.py`](export.py)
- [`export_v1.py`](export_v1.py)
- [`export_v2.py`](export_v2.py)
- [`larkfield.py`](larkfield.py)
- [`seed_history.py`](seed_history.py)

## Steps

1. If your help desk has only a handful of tickets, load the 480 older ones first: 
```
python seed_history.py
```
2. Run the first two tries, checking each export. Note what told you there were more pages, and why the second try stopped: 
```
python export_v1.py && python check.py tickets.jsonl
python export_v2.py; python check.py tickets.jsonl
```
3. Run the final export right after, and note how long it waited, and why: 
```
python export.py && python check.py tickets.jsonl
```
4. Break the API on purpose: three 503 errors, then a 12-second delay (set it back to 0 after a few seconds). Write down each retry and its wait. 
```
curl -s -X POST localhost:8200/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 3, "status": 503}'
curl -s -X POST localhost:8200/_lab/faults -H 'Content-Type: application/json' -d '{"delay_ms": 12000}'
```
5. Prove it: rows written, unique ids, the source's total, and an empty list of missing ids. Run the export twice, and compare the files.

## You're done when

- [ ] `check.py` shows no gaps and no repeats, and the total matches the source.
- [ ] The export finished through the 503s and the delay, waiting as `Retry-After` asked.
- [ ] Two runs give the same file.

## If it doesn't work

- **You get only the first page.** Follow the cursor until there is none. That's the mistake in `export_v1.py`.
- **You get 429 after about 58 tickets.** The export makes one extra request per ticket, as `export_v2.py` does. Use the data in each page instead.
- **The export hangs on the delay.** A call has no timeout. Set one on every request.

## About this kit

Exports every ticket from the lab help desk (paginated, 60 requests a minute per client) without missing or repeating one, through rate limits, server errors and a slow API.

```bash
python seed_history.py                         # lab setup: 480 older tickets loaded into the help desk's database
python export_v1.py && python check.py tickets.jsonl
python export_v2.py; python check.py tickets.jsonl
python export.py && python check.py tickets.jsonl

# break it on purpose (lab-only endpoint)
curl -s -X POST localhost:8200/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 3, "status": 503}'
curl -s -X POST localhost:8200/_lab/faults -H 'Content-Type: application/json' -d '{"delay_ms": 12000}'   # set back to 0 after a few seconds
```

| File | What it is |
|---|---|
| `export_v1.py` | the first try: one request, first page only |
| `export_v2.py` | every page, but one extra request per ticket |
| `export.py` | every page, one request per page, Retry-After, backoff with jitter, timeouts, atomic file |
| `check.py` | rows, repeats and gaps in an export |
| `larkfield.py` | the help desk client (OAuth, from the authentication lesson) |
| `WORKSHEET.md` | the task |

All names and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p4v3](../p4v3/) · [All lessons](../README.md) · [p4v5 →](../p4v5/)
