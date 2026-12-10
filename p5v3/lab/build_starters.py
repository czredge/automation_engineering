"""Create the 'New starters to directory' workflow: HR CSV + badge list -> directory users, validated first."""
import json, sys
from n8n_api import call
cred = json.load(open("cred-ids.json"))
STRIP_ACCENTS = len(sys.argv) > 1 and sys.argv[1] == "fixed"
first, last = "$json.Name.split(',')[1].trim()", "$json.Name.split(',')[0].trim()"
user = f"({first} + '.' + {last}).toLowerCase()" + (".normalize('NFD').replace(/[\\u0300-\\u036f]/g, '')" if STRIP_ACCENTS else "") + ".replace(/\\s+/g, '')"
def node(name, typ, ver, pos, params, **extra): return {"name": name, "type": typ, "typeVersion": ver, "position": pos, "parameters": params, **extra}
field = lambda i, name, expr, typ="string": {"id": f"f{i}", "name": name, "value": "={{ " + expr + " }}", "type": typ}
nodes = [
 node("Run import", "n8n-nodes-base.webhook", 2, [0, 0], {"httpMethod": "GET", "path": "new-starters", "responseMode": "lastNode", "options": {}}, webhookId="new-starters"),
 node("Get HR export", "n8n-nodes-base.httpRequest", 4.2, [220, -100], {"url": "http://localhost:8600/new-starters.csv", "options": {"response": {"response": {"responseFormat": "file"}}}}),
 node("Read CSV", "n8n-nodes-base.extractFromFile", 1, [440, -100], {"operation": "csv", "options": {}}),
 node("Get badges", "n8n-nodes-base.httpRequest", 4.2, [440, 100], {"url": "http://localhost:8600/badges.json", "options": {}}),
 node("Add badge (lookup)", "n8n-nodes-base.merge", 3.2, [660, 0], {"mode": "combine", "combineBy": "combineByFields", "advanced": True,
   "mergeByFields": {"values": [{"field1": "Employee No", "field2": "emp"}]}, "joinMode": "enrichInput1", "options": {}}),
 node("Map to directory", "n8n-nodes-base.set", 3.4, [880, 0], {"mode": "manual", "includeOtherFields": False, "options": {}, "assignments": {"assignments": [
   field(1, "employee_no", "$json['Employee No']"),
   field(2, "username", user),
   field(3, "display_name", f"{first} + ' ' + {last}"),
   field(4, "department", "({ WH: 'warehouse', FIN: 'finance', MKT: 'marketing', SLS: 'sales', IT: 'it' })[$json.Dept] ?? ''"),
   field(5, "email", user + " + '@larkfield.example'"),
   field(6, "start_date", "DateTime.fromFormat($json['Start Date'], 'dd/MM/yyyy').toISODate()"),
   field(7, "badge", "$json.badge ?? ''")]}}),
 node("Validate", "n8n-nodes-base.code", 2, [1100, 0], {"jsCode": open("validate_starters.js").read()}),
 node("Valid?", "n8n-nodes-base.if", 2.2, [1320, 0], {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "strict", "version": 2}, "combinator": "and",
   "conditions": [{"id": "v", "leftValue": "={{ $json.problems.length }}", "rightValue": 0, "operator": {"type": "number", "operation": "equals"}}]}, "options": {}}),
 node("Create user", "n8n-nodes-base.httpRequest", 4.2, [1540, -100], {"method": "POST", "url": "http://localhost:8100/users",
   "authentication": "genericCredentialType", "genericAuthType": "httpHeaderAuth", "sendBody": True, "specifyBody": "json",
   "jsonBody": "={{ JSON.stringify({ username: $json.username, display_name: $json.display_name, department: $json.department, email: $json.email }) }}",
   "options": {"response": {"response": {"neverError": True, "fullResponse": True}}}}, credentials={"httpHeaderAuth": {"id": cred["directory"], "name": "Directory token"}}),
 node("Report", "n8n-nodes-base.code", 2, [1760, 0], {"jsCode": open("report_starters.js").read()}),
]
c = lambda b, i=0: {"node": b, "type": "main", "index": i}
connections = {"Run import": {"main": [[c("Get HR export"), c("Get badges")]]}, "Get HR export": {"main": [[c("Read CSV")]]},
  "Read CSV": {"main": [[c("Add badge (lookup)", 0)]]}, "Get badges": {"main": [[c("Add badge (lookup)", 1)]]},
  "Add badge (lookup)": {"main": [[c("Map to directory")]]}, "Map to directory": {"main": [[c("Validate")]]},
  "Validate": {"main": [[c("Valid?")]]}, "Valid?": {"main": [[c("Create user")], []]}, "Create user": {"main": [[c("Report")]]}}
wf = {"name": "New starters to directory", "nodes": nodes, "connections": connections, "settings": {"executionOrder": "v1"}}
json.dump(wf, open("new-starters.json", "w"), indent=1)
existing = [w for w in call("GET", "/workflows")["data"] if w["name"] == wf["name"]]
if existing:
    wid = existing[0]["id"]; call("POST", f"/workflows/{wid}/deactivate"); call("PUT", f"/workflows/{wid}", json=wf)
else:
    wid = call("POST", "/workflows", json=wf)["id"]
call("POST", f"/workflows/{wid}/activate")
print(f"workflow {wid} active: GET http://localhost:5678/webhook/new-starters" + (" (accents stripped)" if STRIP_ACCENTS else ""))
