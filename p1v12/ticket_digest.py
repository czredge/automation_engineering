"""Hourly ticket digest: count open help desk tickets and post a summary to the team chat.
Reads its credentials from the file in DIGEST_ENV (default /etc/ticket-digest/digest.env)."""
import collections, json, os, urllib.parse, urllib.request
cfg = dict(l.strip().split("=", 1) for l in open(os.environ.get("DIGEST_ENV", "/etc/ticket-digest/digest.env")) if "=" in l)
def call(url, data=None, headers={}, form=False):
    body = urllib.parse.urlencode(data).encode() if form else (json.dumps(data).encode() if data is not None else None)
    req = urllib.request.Request(url, body, {**headers, "Content-Type": "application/x-www-form-urlencoded" if form else "application/json"})
    with urllib.request.urlopen(req, timeout=10) as r: return json.loads(r.read())
tok = call(f"{cfg['HELPDESK_URL']}/oauth/token", {"grant_type": "client_credentials", "client_id": cfg["HELPDESK_CLIENT"],
           "client_secret": cfg["HELPDESK_SECRET"], "scope": "tickets:read"}, form=True)["access_token"]
items = call(f"{cfg['HELPDESK_URL']}/tickets?status=open&limit=100", headers={"Authorization": f"Bearer {tok}"})["items"]
by = collections.Counter(t["priority"] for t in items)
text = f"Open tickets: {len(items)} (" + ", ".join(f"{p} {by[p]}" for p in ("urgent", "high", "normal", "low") if by[p]) + ")" + (f"; oldest HD-{items[0]['id']}" if items else "")
call(f"{cfg['CHAT_URL']}/api/channels/general/messages", {"author": "ticket-digest", "text": text}, {"Authorization": "Bearer " + cfg["CHAT_BOT_TOKEN"]})
print(f"posted: {text}")
