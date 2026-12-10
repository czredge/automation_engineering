# Lab: pagination, rate limits and reliability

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
