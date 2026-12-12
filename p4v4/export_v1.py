"""First try: export every ticket to tickets.jsonl."""
import json
from larkfield import HelpDesk
hd = HelpDesk("report-bot", "tickets:read")
items = hd.request("GET", "/tickets")["items"]
with open("tickets.jsonl", "w") as f:
    for t in items:
        f.write(json.dumps(t) + "\n")
print(f"exported {len(items)} tickets")
