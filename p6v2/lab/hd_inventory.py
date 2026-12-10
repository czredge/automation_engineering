"""Which help desk calls does each automation make, and what scope does each call need?  (from the code, not the log)"""
import re, sys
from pathlib import Path
sys.path.insert(0, "../n8n"); from n8n_api import call
NEED = {"GET": "tickets:read", "POST /tickets": "tickets:create", "PATCH": "tickets:update", "POST /webhooks": "webhooks:manage"}
def need(method, path):
    return NEED.get(f"{method} {path.split('?')[0].rstrip('/')}") or NEED.get(method, "?")
rows = []
for name, f in [("offboarding: job_assets", "../events/job_assets.py"), ("webhook setup: register.py", "../n8n/register.py"), ("export", "../export/export.py"), ("stage check", "../stage4/check.py")]:
    text = Path(f).read_text(); client = re.search(r'HelpDesk\(("([\w-]+)")?', text).group(2) or "integration (default)"
    for m, p in re.findall(r'request\("(\w+)", f?"(/[\w/]+)', text): rows.append((name, client, f"{m} {p}", need(m, p)))
for w in call("GET", "/workflows")["data"]:
    for n in w["nodes"]:
        cred = (n.get("credentials") or {}).get("oAuth2Api")
        if cred and "8200" in n["parameters"].get("url", ""):
            path = "/" + n["parameters"]["url"].split("8200/")[1].split("/")[0]
            m = n["parameters"].get("method", "GET"); rows.append((f"n8n: {w['name']}", cred["name"], f"{m} {path}", need(m, path)))
print(f"{'automation':<30} {'client':<24} {'call':<16} needs")
for r in rows: print(f"{r[0]:<30} {r[1]:<24} {r[2]:<16} {r[3]}")
