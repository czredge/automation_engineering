"""Second try: follow next_cursor through every page, and fetch each ticket's full record."""
import json
from larkfield import HelpDesk
hd = HelpDesk("report-bot", "tickets:read")
cursor, n, pages = 0, 0, 0
with open("tickets.jsonl", "w") as f:
    while cursor is not None:
        page = hd.request("GET", "/tickets", params={"limit": 50, "cursor": cursor}); pages += 1
        for t in page["items"]:
            f.write(json.dumps(hd.request("GET", f"/tickets/{t['id']}")) + "\n"); n += 1
        cursor = page["next_cursor"]
print(f"exported {n} tickets in {pages} pages")
