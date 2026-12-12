"""Create the 'Workflow errors' alert workflow, and make other workflows use it. python build_errors.py <workflow name>..."""
import json, sys
from n8n_api import call
cred = json.load(open("cred-ids.json"))
def node(name, typ, ver, pos, params, **extra): return {"name": name, "type": typ, "typeVersion": ver, "position": pos, "parameters": params, **extra}
TEXT = ("'Workflow failed: ' + $json.workflow.name + '\\nStep: ' + $json.execution.lastNodeExecuted + '\\nError: ' + $json.execution.error.message"
        " + '\\nRun: ' + $json.execution.url")
nodes = [
 node("When a workflow fails", "n8n-nodes-base.errorTrigger", 1, [0, 0], {}),
 node("Alert in chat", "n8n-nodes-base.httpRequest", 4.2, [240, 0], {"method": "POST", "url": "http://localhost:8300/api/channels/it-ops/messages",
   "authentication": "genericCredentialType", "genericAuthType": "httpHeaderAuth", "sendBody": True, "specifyBody": "json",
   "jsonBody": "={{ JSON.stringify({ author: 'n8n-alerts', text: " + TEXT + " }) }}", "options": {"timeout": 5000}},
   credentials={"httpHeaderAuth": {"id": cred["chat"], "name": "Chat bot token"}}, onError="continueRegularOutput"),
 node("Email the owner", "n8n-nodes-base.emailSend", 2.1, [480, 0], {"fromEmail": "n8n-alerts@larkfield.example", "toEmail": "ana.ruiz@larkfield.example",
   "subject": "=Workflow failed: {{ $('When a workflow fails').item.json.workflow.name }}", "emailFormat": "text",
   "text": "={{ " + TEXT.replace("$json", "$('When a workflow fails').item.json") + " }}\n\nChat alert: {{ $json.error ? 'FAILED (' + $json.error.message + ')' : 'sent' }}", "options": {}},
   credentials={"smtp": {"id": cred["smtp"], "name": "Lab mail (Mailpit)"}}),
]
connections = {"When a workflow fails": {"main": [[{"node": "Alert in chat", "type": "main", "index": 0}]]},
               "Alert in chat": {"main": [[{"node": "Email the owner", "type": "main", "index": 0}]]}}
wf = {"name": "Workflow errors", "nodes": nodes, "connections": connections, "settings": {"executionOrder": "v1"}}
json.dump(wf, open("workflow-errors.json", "w"), indent=1)
all_wf = call("GET", "/workflows")["data"]
existing = [w for w in all_wf if w["name"] == wf["name"]]
eid = existing[0]["id"] if existing else call("POST", "/workflows", json=wf)["id"]
if existing: call("PUT", f"/workflows/{eid}", json=wf)
for name in sys.argv[1:]:
    w = [x for x in all_wf if x["name"] == name][0]
    full = call("GET", f"/workflows/{w['id']}")
    body = {k: full[k] for k in ("name", "nodes", "connections")} | {"settings": {**{k: v for k, v in full["settings"].items() if k in ("executionOrder", "saveDataSuccessExecution", "saveDataErrorExecution")}, "errorWorkflow": eid}}
    call("PUT", f"/workflows/{w['id']}", json=body)
    print(f"'{name}' now reports failures to 'Workflow errors' ({eid})")
