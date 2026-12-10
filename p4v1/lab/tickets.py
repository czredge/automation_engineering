"""Create, read, update and close a ticket in the lab help desk API, with requests."""
import subprocess, requests

BASE = "http://localhost:8200"
token = subprocess.run(["./get-token.sh"], capture_output=True, text=True, check=True).stdout.strip()
s = requests.Session()
s.headers["Authorization"] = f"Bearer {token}"   # every request in this session sends it

r = s.post(f"{BASE}/tickets", json={"title": "Monitor flickers", "requester": "wei.zhang", "priority": "low"}, timeout=10)
r.raise_for_status()                              # turns 4xx/5xx into an exception instead of carrying on
ticket = r.json()
print(r.status_code, "created ticket", ticket["id"], ticket["status"])

ticket = s.get(f"{BASE}/tickets/{ticket['id']}", timeout=10).json()
print("read:", ticket["title"], "|", ticket["priority"], "|", ticket["status"])

for change in ({"status": "in_progress", "assignee": "sam.patel"}, {"status": "resolved"}, {"status": "closed"}):
    r = s.patch(f"{BASE}/tickets/{ticket['id']}", json=change, timeout=10)
    r.raise_for_status()
    print(r.status_code, "now", r.json()["status"])

r = s.get(f"{BASE}/tickets/12345", timeout=10)
print(r.status_code, r.json())
r.raise_for_status()
