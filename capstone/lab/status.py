"""Where things stand for a ticket: the ticket, the user's groups, and the assistant's audit trail. python status.py <ticket>"""
import json, sys, requests
from larkfield import HelpDesk
n = int(sys.argv[1]); hd = HelpDesk("report-bot", "tickets:read"); t = hd.request("GET", f"/tickets/{n}")
for e in map(json.loads, open("audit.jsonl")):
    if e["ticket"] == n: print(f"{e['at']}  {e['step']:<18} " + json.dumps({k: v for k, v in e.items() if k not in ('at', 'actor', 'run', 'ticket', 'step')})[:100])
u = requests.get(f"http://localhost:8100/users/{t['requester']}", headers={"Authorization": "Bearer " + open("/srv/auto-lab/secrets/dir-svc-access-read").read().strip()}, timeout=10).json()
print(f"ticket HD-{n}: {t['status']}; {u['username']} is in: {', '.join(u['groups']) or 'no groups'}")
print("comments: " + " | ".join(c["author"] + ": " + c["text"][:90] for c in hd.request("GET", f"/tickets/{n}/comments")))
