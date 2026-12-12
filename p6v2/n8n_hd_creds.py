"""One help desk credential per n8n workflow, each with its own client and only its scope, usable only against the help desk.
(The API key can create credentials but not change them: create new ones, then switch each workflow.)"""
import json, sys
sys.path.insert(0, "../p5v1"); from n8n_api import call
clients = json.load(open("/srv/auto-lab/secrets/ticketing-clients.json"))
PLAN = {"Laptop request": ("n8n-laptop", "tickets:create"), "Ticket to chat": ("n8n-ticket-to-chat", "tickets:update")}
for wname, (client, scope) in PLAN.items():
    cred = call("POST", "/credentials", json={"name": f"Help desk ({client})", "type": "oAuth2Api", "data": {
        "grantType": "clientCredentials", "accessTokenUrl": "http://localhost:8200/oauth/token", "clientId": client,
        "clientSecret": clients[client]["secret"], "scope": scope, "authentication": "body",
        "allowedHttpRequestDomains": "domains", "allowedDomains": "localhost"}})
    w = [x for x in call("GET", "/workflows")["data"] if x["name"] == wname][0]
    n = 0
    for node in w["nodes"]:
        if "oAuth2Api" in (node.get("credentials") or {}): node["credentials"]["oAuth2Api"] = {"id": cred["id"], "name": cred["name"]}; n += 1
    body = {k: w[k] for k in ("name", "nodes", "connections")}
    body["settings"] = {k: v for k, v in w["settings"].items() if k in ("executionOrder", "saveDataSuccessExecution", "errorWorkflow", "timezone", "callerPolicy")}
    call("PUT", f"/workflows/{w['id']}", json=body); print(f"{wname}: {n} node(s) now use '{cred['name']}' ({scope})")
