"""Check the whole process end to end: every request reached an end, and the directory agrees with the audit trail."""
import sqlite3, sys, requests
sys.path.insert(0, "../p5v1"); from n8n_api import call
H = {"Authorization": "Bearer " + open("/srv/auto-lab/secrets/dir-it-ops-tools").read().strip()}
END = {"closed", "rejected", "escalated", "notified", "revoked", "REFUSED", "failed", "refused"}   # refused: the workflow answered "we can't take this one"
import datetime
rows = sqlite3.connect("audit.db").execute("SELECT request_id, action, detail FROM audit ORDER BY seq").fetchall()
last_at = dict(sqlite3.connect("audit.db").execute("SELECT request_id, max(at) FROM audit GROUP BY request_id").fetchall())
WAIT = datetime.timedelta(days=3)   # the approver has 3 days; until then a request may rightly sit at "approval asked"
reqs = {}
for rid, action, detail in rows: reqs.setdefault(rid, []).append((action, detail))
problems = 0
for rid, steps in reqs.items():
    actions = [a for a, _ in steps]; last = actions[-1]
    note = ""
    if "provisioned" in actions:
        user, group = steps[actions.index("provisioned")][1].split(" added to ")
        u = requests.get(f"http://localhost:8100/users/{user}", headers=H).json()
        has = group in u["groups"]
        should = last != "revoked" and u["enabled"]          # a leaver loses every group (offboarding)
        note = f"directory: {user} {'in' if has else 'NOT in'} {group}"
        if has != should: note += "  <-- MISMATCH"; problems += 1
    age = datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(last_at[rid].replace("Z", "+00:00"))
    if last == "approval asked" and age < WAIT: note += f"  (waiting for the approver, {int(age.total_seconds() // 60)} min so far)"
    elif last not in END: note += f"  <-- stuck at '{last}'"; problems += 1
    print(f"{rid:<7} {' > '.join(actions):<80} {note}")
# the other side: every run of the workflow that got past "Prepare request" must have left a trail
wf = [w for w in call("GET", "/workflows")["data"] if w["name"] == "Access request"][0]
for e in call("GET", "/executions", params={"workflowId": wf["id"], "limit": 100, "includeData": "true"})["data"]:
    run = e["data"]["resultData"]["runData"]
    if "Prepare request" in run and not run["Prepare request"][0].get("error") and f"AR-{e['id']}" not in reqs:
        print(f"AR-{e['id']:<4} n8n run #{e['id']} ({e['status']}) left no audit trail  <-- MISSING"); problems += 1
print(f"\n{len(reqs)} requests, {problems} problem(s)")
