"""Tests for the Access request workflow, run against a deployed copy (staging by default).
python tests/test_access.py [access-request-staging]"""
import json, subprocess, sys, time, os, requests
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from n8n_api import call
FORM = sys.argv[1] if len(sys.argv) > 1 else "access-request-staging"
NAME = "Access request" + (" [staging]" if FORM.endswith("staging") else "")
wid = [w for w in call("GET", "/workflows")["data"] if w["name"] == NAME][0]["id"]
def submit(user, group):
    subprocess.run(["/usr/local/bin/python3", os.path.join(os.path.dirname(__file__), "submit.py"), user, group, "test", "", FORM], check=True, capture_output=True)
    time.sleep(3)
    e = call("GET", "/executions", params={"workflowId": wid, "limit": 1, "includeData": "true"})["data"][0]
    return e["status"], e["data"]["resultData"].get("lastNodeExecuted")
def mail_to(addr):
    m = requests.get("http://localhost:8025/api/v1/messages", params={"limit": 1}).json()["messages"][0]
    return m["To"][0]["Address"] == addr, m["Subject"]
CASES = [("disabled account is refused; IT is told", "marcus.hill", "vpn-users", ("success", "Tell requester: refused"), "it-ops@larkfield.example"),   # they've left: tell IT, not them
         ("unknown account is refused; IT is told", "nobody.here", "finance", ("success", "Tell requester: refused"), "it-ops@larkfield.example"),
         ("valid request waits for its approver", "aisha.bello", "finance", ("waiting", "Wait for approver"), "dana.kim@larkfield.example")]
failed = 0
for title, user, group, want, to in CASES:
    got = submit(user, group); ok_mail, subject = mail_to(to)
    ok = got == want and ok_mail; failed += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {title:<42} {got[0]} at '{got[1]}'; mail: {subject[:60]}")
# not covered yet: the directory being down (the lab's fault switch only breaks writes, and this is a read)
print(f"{len(CASES) - failed} of {len(CASES)} passed"); sys.exit(1 if failed else 0)
