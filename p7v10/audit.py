"""Everything that happened to a ticket: the assistant's steps (audit.jsonl), the approval decision (approvals.db),
and the ticket as it is now. python audit.py <ticket number>"""
import json, sqlite3, sys, time
from larkfield import HelpDesk
n = int(sys.argv[1])
for e in map(json.loads, open("audit.jsonl")):
    if e["ticket"] == n: print(f"{e['at']}  {e['actor']:<17} {e['step']:<18} " + json.dumps({k: v for k, v in e.items() if k not in ("at", "actor", "ticket", "step", "run")})[:90])
db = sqlite3.connect("approvals.db")
for sid, status, by, at, actions in db.execute("SELECT id, status, decided_by, decided_at, actions FROM sets WHERE evidence LIKE ? ORDER BY created", (f'%"id": {n},%',)):
    when = time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(at)) if at else "-"
    print(f"{when}  {by or '-':<17} {status:<18} {sid}: {', '.join(a['tool'] for a in json.loads(actions))}")
hd = HelpDesk("report-bot", "tickets:read"); t = hd.request("GET", f"/tickets/{n}")
print(f"now: {t['status']}, {t['priority']} priority, assigned to {t['assignee']}; comments: " + " | ".join(c["author"] + ": " + c["text"][:60] for c in hd.request("GET", f"/tickets/{n}/comments")))
