"""Read-only access to the practice lab's help desk (the report-bot client: tickets:read only)."""
import os
import json, urllib.parse, urllib.request
ENV = dict(l.rstrip("\n").split("=", 1) for l in open(os.path.expanduser("~/practice-lab/.env")) if "=" in l)
def _call(url, data=None, headers={}, form=False):
    body = urllib.parse.urlencode(data).encode() if form else None
    req = urllib.request.Request(url, body, {**headers, "Content-Type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(req, timeout=10) as r: return json.loads(r.read())
def _token():
    c = json.loads(ENV["TICKETING_CLIENTS"])["report-bot"]
    return _call("http://127.0.0.1:8200/oauth/token", {"grant_type": "client_credentials", "client_id": "report-bot", "client_secret": c["secret"], "scope": "tickets:read"}, form=True)["access_token"]
def open_tickets():
    return _call("http://127.0.0.1:8200/tickets?status=open&limit=100", headers={"Authorization": f"Bearer {_token()}"})["items"]
def ticket(n):
    return _call(f"http://127.0.0.1:8200/tickets/{n}", headers={"Authorization": f"Bearer {_token()}"})
