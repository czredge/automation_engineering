"""Cleanup job 3: open one ticket to collect the leaver's equipment, however many times the event arrives.

Creating a ticket is not safe to repeat, so the job remembers what it has done (handled.db):
- by event id: the same event delivered twice is skipped
- by person: a second, different 'left' event for the same person is skipped too (one collection per leaver)
"""
import sqlite3, requests
from hr_events import consume, Permanent
from larkfield import HelpDesk
KEY = open("/srv/auto-lab/work/assets/onboarding.key").read().strip()
hd = HelpDesk("offboarding-assets", "tickets:create")   # ask only for what this job does
db = sqlite3.connect("handled.db", isolation_level=None)
db.execute("CREATE TABLE IF NOT EXISTS handled (event_id TEXT PRIMARY KEY, username TEXT, ticket INT)")

def handle(e):
    seen = db.execute("SELECT event_id, ticket FROM handled WHERE event_id = ? OR username = ?", (e["event_id"], e["username"])).fetchone()
    if seen:
        why = "same event" if seen[0] == e["event_id"] else f"same person, earlier event {seen[0]}"
        print(f"[assets]  {e['event_id']}: skipped ({why})" + (f"; collection ticket is HD-{seen[1]}" if seen[1] else ""), flush=True); return
    r = requests.get("http://localhost:8500/assets", params={"owner": e["username"]}, headers={"X-API-Key": KEY}, timeout=10)
    if 400 <= r.status_code < 500: raise Permanent(f"asset API said {r.status_code} for {e['username']}: {r.text[:120]}")
    r.raise_for_status()                              # 5xx or no answer: crash, the event stays queued, try again after restart
    assets = r.json()
    if not assets:                                    # nothing to collect: record it, but don't open an empty ticket
        db.execute("INSERT INTO handled VALUES (?, ?, NULL)", (e["event_id"], e["username"]))
        print(f"[assets]  {e['event_id']}: {e['username']} has no assets; no ticket", flush=True); return
    t = hd.request("POST", "/tickets", json={"title": f"Collect {len(assets)} assets from leaver {e['username']}", "requester": "hr.system",
                   "priority": "normal", "description": "Tags: " + ", ".join(a["tag"] for a in assets)})
    db.execute("INSERT INTO handled VALUES (?, ?, ?)", (e["event_id"], e["username"], t["id"]))
    print(f"[assets]  {e['event_id']}: ticket HD-{t['id']} to collect {len(assets)} assets", flush=True)
consume("cleanup.assets", handle)
