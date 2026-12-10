"""Give n8n its own directory account: a new credential, and every workflow that used the shared one switched to it.
(This API key may create credentials but not change them, so: create new, then switch.)"""
import json
from n8n_api import call
cred = json.load(open("cred-ids.json"))
new = call("POST", "/credentials", json={"name": "Directory (svc-n8n)", "type": "httpHeaderAuth",
           "data": {"name": "Authorization", "value": "Bearer " + open("/srv/auto-lab/secrets/dir-svc-n8n").read().strip()}})
for w in call("GET", "/workflows")["data"]:
    changed = 0
    for n in w["nodes"]:
        for k, c in (n.get("credentials") or {}).items():
            if c["id"] == cred["directory"]: n["credentials"][k] = {"id": new["id"], "name": new["name"]}; changed += 1
    if changed:
        body = {k: w[k] for k in ("name", "nodes", "connections")}; body["settings"] = {k: v for k, v in w["settings"].items() if k in ("executionOrder", "saveDataSuccessExecution", "errorWorkflow", "timezone", "callerPolicy")}
        call("PUT", f"/workflows/{w['id']}", json=body); print(f"{w['name']}: {changed} node(s) now use {new['name']}")
cred["directory_old"], cred["directory"] = cred["directory"], new["id"]; json.dump(cred, open("cred-ids.json", "w"))
