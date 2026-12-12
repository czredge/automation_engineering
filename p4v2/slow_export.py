"""First try: get a token once, then work through the tickets slowly (each one takes a few seconds)."""
import json, os, time, requests
c = json.load(open(os.path.expanduser("~/.lab/ticketing-clients.json")))["report-bot"]
BASE = "http://localhost:8200"
r = requests.post(f"{BASE}/oauth/token", data={"grant_type": "client_credentials", "client_id": "report-bot",
                                                 "client_secret": c["secret"], "scope": "tickets:read"}, timeout=10)
r.raise_for_status()
token = r.json()["access_token"]
print(f"token valid for {r.json()['expires_in']} s")
start = time.time()
for tid in range(1, 9):
    r = requests.get(f"{BASE}/tickets/{tid}", headers={"Authorization": f"Bearer {token}"}, timeout=10)
    print(f"{time.time() - start:5.1f}s ticket {tid}: {r.status_code} {r.json().get('title', r.json().get('detail'))}")
    r.raise_for_status()
    time.sleep(5)          # stands in for real work on each ticket
