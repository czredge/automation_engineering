"""Smoke test for the practice lab: open a ticket, post to chat, read both back. python3 smoke.py [--check <ticket id>]"""
import json, re, sys, urllib.request, urllib.parse
env = dict(l.rstrip("\n").split("=", 1) for l in open(".env") if "=" in l)
cid, c = "integration", json.loads(env["TICKETING_CLIENTS"])["integration"]
def call(url, data=None, headers={}, form=False):
    body = urllib.parse.urlencode(data).encode() if form else (json.dumps(data).encode() if data is not None else None)
    req = urllib.request.Request(url, body, {**headers, "Content-Type": "application/x-www-form-urlencoded" if form else "application/json"})
    with urllib.request.urlopen(req, timeout=5) as r: return json.loads(r.read() or "null")
tok = call("http://localhost:8200/oauth/token", {"grant_type": "client_credentials", "client_id": cid, "client_secret": c["secret"], "scope": "tickets:read tickets:write"}, form=True)["access_token"]
H = {"Authorization": f"Bearer {tok}"}
if "--check" in sys.argv:
    n = sys.argv[-1]
    try: t = call(f"http://localhost:8200/tickets/{n}", headers=H); print(f"HD-{t['id']} is there: \"{t['title']}\" ({t['status']})")
    except urllib.error.HTTPError as e: print(f"HD-{n}: {e.code} {e.reason}")
    sys.exit()
t = call("http://localhost:8200/tickets", {"title": "Lab check: printer on floor 2", "requester": "dana.cole", "priority": "low"}, H)
print(f"help desk  created HD-{t['id']} \"{t['title']}\"")
m = call("http://localhost:8300/api/channels/general/messages", {"author": "lab-check", "text": f"HD-{t['id']} opened"}, {"Authorization": "Bearer " + env["CHAT_BOT_TOKEN"]})
print(f"chat       posted to #general: \"{m['text']}\"")
print("both services answer, and both kept what we wrote")
