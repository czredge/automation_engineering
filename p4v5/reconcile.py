"""Webhooks can be lost (receiver down, network blip; this help desk doesn't retry).
Poll everything since the last checkpoint, and add what's missing.

The checkpoint is where the previous reconcile finished, not the newest event:
a lost event can sit *before* the newest one we received.
"""
import json, pathlib
from larkfield import HelpDesk
have = {json.loads(l)["ticket"]["id"] for l in open("events.jsonl")}
cp = pathlib.Path("reconcile-cursor")
cursor = int(cp.read_text()) if cp.exists() else min(have) - 1
start, found, last = cursor, [], cursor
hd = HelpDesk("report-bot", "tickets:read")
while cursor is not None:
    page = hd.request("GET", "/tickets", params={"limit": 100, "cursor": cursor})
    found += [t for t in page["items"] if t["id"] not in have]
    last = page["items"][-1]["id"] if page["items"] else last
    cursor = page["next_cursor"]
with open("events.jsonl", "a") as f:
    for t in found:
        f.write(json.dumps({"event": "ticket.created", "ticket": t, "source": "reconcile"}) + "\n")
cp.write_text(str(last))
span = f"checked HD-{start + 1}..HD-{last}" if last > start else f"nothing new after HD-{start}"
print(f"{span}; found {len(found)} missed: {', '.join('HD-%d' % t['id'] for t in found) or 'none'}")
