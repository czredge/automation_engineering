"""Export every ticket to tickets.jsonl: every page, each ticket once, through rate limits and errors.

- follows next_cursor (cursor pagination: new tickets can't shift the pages)
- one request per page: the list already has every field
- 429: waits as long as Retry-After says
- 5xx and timeouts: retries with exponential backoff and jitter, up to 5 tries
- writes to a temporary file and renames it at the end, so a failed run never leaves half an export
"""
import json, os, random, time, requests
from larkfield import HelpDesk

hd = HelpDesk("report-bot", "tickets:read")

def get_page(cursor, tries=5):
    for attempt in range(1, tries + 1):
        try:
            return hd.request("GET", "/tickets", params={"limit": 100, "cursor": cursor})
        except requests.HTTPError as e:
            code = e.response.status_code
            if code == 429:
                wait = int(e.response.headers.get("Retry-After", "5"))
                print(f"  429 rate limited: waiting {wait} s (Retry-After)"); time.sleep(wait); continue
            if code < 500 or attempt == tries: raise
            reason = code
        except (requests.Timeout, requests.ConnectionError) as e:
            if attempt == tries: raise
            reason = type(e).__name__
        wait = min(30, 2 ** (attempt - 1)) + random.uniform(0, 0.5)
        print(f"  {reason} on try {attempt}: retrying in {wait:.1f} s")
        time.sleep(wait)
    raise RuntimeError(f"gave up on cursor {cursor}")

cursor, n, pages, t0 = 0, 0, 0, time.time()
with open("tickets.jsonl.tmp", "w") as f:
    while cursor is not None:
        page = get_page(cursor); pages += 1
        for t in page["items"]:
            f.write(json.dumps(t) + "\n"); n += 1
        cursor = page["next_cursor"]
os.replace("tickets.jsonl.tmp", "tickets.jsonl")
print(f"exported {n} tickets in {pages} pages, {time.time() - t0:.1f} s")
