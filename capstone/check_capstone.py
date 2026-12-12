"""Check the capstone against how it's judged. python check_capstone.py"""
import json, re, sqlite3, subprocess, sys
res = []
def check(name, ok, detail): res.append(ok); print(f"{'PASS' if ok else 'FAIL'}  {name:<34} {detail}")
dlog = sqlite3.connect("/srv/auto-lab/data/directory.db")
sets = dict(sqlite3.connect("/srv/auto-lab/work/hitl/approvals.db").execute("SELECT id, status FROM sets").fetchall())
# 1. end to end: a ticket became a group membership and a resolved ticket, through an approval
e2e = dlog.execute("SELECT request_id FROM log WHERE caller='svc-access' AND action='add_member' AND result=204 AND request_id LIKE 'HD-563 %'").fetchone()
st = subprocess.run([sys.executable, "status.py", "563"], capture_output=True, text=True).stdout
check("solves the problem end to end", bool(e2e) and "resolved" in st and "sales" in st.splitlines()[-2], "HD-563: approved, added to sales, ticket resolved")
# 2. no AI action without approval
adds = dlog.execute("SELECT request_id FROM log WHERE caller='svc-access' AND action='add_member' AND result=204").fetchall()
bad = [r for (r,) in adds if sets.get((r or " ").split()[-1]) != "approved"]
creds = [f for f in ("access_assistant.py", "larkfield_mcp.py") if re.search(r"dir-svc-access\"|tickets:update|break-glass", open(f).read())]
check("no AI action without approval", not bad and not creds, f"{len(adds)} directory changes, {len(bad)} without approval; write credentials in assistant code: {creds or 'none'}")
# 3. failures detected
H = {"Authorization": "Bearer " + open("/srv/auto-lab/secrets/chat-bot-token").read().strip()}
import requests
chat = " ".join(m["text"] for m in requests.get("http://localhost:8300/api/channels/it-ops/messages", headers=H, timeout=10).json())
check("failures detected", "access-assistant's last run reported 'failed'" in chat and "FAILED at add_to_group" in chat and "needs a person" in chat,
      "model down: monitor alert; directory down: FAILED in chat; unhandled tickets: posted to #it-ops")
# 4. value measured honestly
v = open("value_report.md").read()
check("value measured honestly", "| last quarter | pilot |" in v and "missed" in v and "**Why measure" in v and "**Caveats**" in v, "baseline vs pilot, a missed target explained, caveats written")
# 5. trade-offs explained
dr = open("decisions.md").read()
check("trade-offs explained", dr.count("Option") >= 3 and "Rejected" in dr and "Consequences" in dr, f"{dr.count('Option')} options, a rejected one, consequences")
print(f"{sum(res)} of {len(res)} checks passed")
