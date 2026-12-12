"""Cleanup job 3 (first try): open a ticket to collect the leaver's equipment."""
import requests
from hr_events import consume
from larkfield import HelpDesk
KEY = open("/srv/auto-lab/work/assets/onboarding.key").read().strip()
hd = HelpDesk()
def handle(e):
    assets = requests.get("http://localhost:8500/assets", params={"owner": e["username"]}, headers={"X-API-Key": KEY}, timeout=10).json()
    t = hd.request("POST", "/tickets", json={"title": f"Collect {len(assets)} assets from leaver {e['username']}", "requester": "hr.system",
                   "priority": "normal", "description": "Tags: " + ", ".join(a["tag"] for a in assets)})
    print(f"[assets]  {e['event_id']}: ticket HD-{t['id']} to collect {len(assets)} assets", flush=True)
consume("cleanup.assets", handle)
