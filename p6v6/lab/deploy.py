"""Deploy a workflow JSON from this repo to n8n, and log which commit went where.
  python deploy.py workflows/access-request.json            production
  python deploy.py workflows/access-request.json --staging  a separate copy: own name and form, and it provisions nothing
  python deploy.py workflows/access-request.json --diff     compare with what's running (drift check), change nothing"""
import copy, datetime, json, subprocess, sys
from n8n_api import call
path, staging, diff = sys.argv[1], "--staging" in sys.argv, "--diff" in sys.argv
wf = json.load(open(path))
if staging:
    wf = json.loads(json.dumps(wf).replace("access-request", "access-request-staging").replace("access-approval", "access-approval-staging"))
    wf["name"] += " [staging]"
    for n in wf["nodes"]:                      # staging publishes to routing keys nothing is bound to: no access granted, no audit rows
        if n["type"] == "n8n-nodes-base.rabbitmq": n["parameters"]["routingKey"] += "-staging"
KEEP = lambda w: {"nodes": sorted(({k: n.get(k) for k in ("name", "type", "typeVersion", "parameters", "credentials")} for n in w["nodes"]), key=lambda n: n["name"]),
                  "connections": w["connections"], "settings": {k: w["settings"].get(k) for k in ("executionOrder", "errorWorkflow")}}
live = [w for w in call("GET", "/workflows")["data"] if w["name"] == wf["name"]]
if diff:
    a, b = json.dumps(KEEP(live[0]), indent=1, sort_keys=True).splitlines(), json.dumps(KEEP(wf), indent=1, sort_keys=True).splitlines()
    import difflib; d = list(difflib.unified_diff(a, b, "running", path, lineterm="", n=1))
    print("\n".join(d) if d else f"no drift: '{wf['name']}' matches {path}"); sys.exit(1 if d else 0)
commit = subprocess.run(["git", "log", "-1", "--format=%h %s", "--", path], capture_output=True, text=True).stdout.strip() or "(uncommitted)"
if subprocess.run(["git", "status", "--porcelain", "--", path], capture_output=True, text=True).stdout.strip(): sys.exit(f"{path} has uncommitted changes: commit first, so the deploy can be traced and undone")
body = {k: wf[k] for k in ("name", "nodes", "connections", "settings")}
if live:
    wid = live[0]["id"]; call("POST", f"/workflows/{wid}/deactivate"); call("PUT", f"/workflows/{wid}", json=body)
else:
    wid = call("POST", "/workflows", json=body)["id"]
call("POST", f"/workflows/{wid}/activate")
line = f"{datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')}  {'staging' if staging else 'production':<10}  {wf['name']:<28}  {commit}"
open("deployments.log", "a").write(line + "\n"); print("deployed:", line)
