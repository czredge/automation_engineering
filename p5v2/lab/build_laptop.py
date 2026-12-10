"""Create the 'Laptop request' workflow: form -> manager lookup -> approval email -> wait -> ticket or rejection."""
import json, sys
from n8n_api import call
cred = json.load(open("cred-ids.json"))
if "smtp" not in cred:
    cred["smtp"] = call("POST", "/credentials", json={"name": "Lab mail (Mailpit)", "type": "smtp",
        "data": {"user": "", "password": "", "host": "localhost", "port": 1025, "secure": False, "disableStartTls": True}})["id"]
    json.dump(cred, open("cred-ids.json", "w"))
WAIT = sys.argv[1] if len(sys.argv) > 1 else "3d"          # how long the manager has to answer
amount, unit = int(WAIT[:-1]), {"m": "minutes", "h": "hours", "d": "days"}[WAIT[-1]]
MANAGERS = open("managers.js").read()

def node(name, typ, ver, pos, params, **extra): return {"name": name, "type": typ, "typeVersion": ver, "position": pos, "parameters": params, **extra}
mail = lambda name, pos, to, subject, text: node(name, "n8n-nodes-base.emailSend", 2.1, pos, {
    "fromEmail": "it-automation@larkfield.example", "toEmail": to, "subject": subject, "emailFormat": "text", "text": text, "options": {}},
    credentials={"smtp": {"id": cred["smtp"], "name": "Lab mail (Mailpit)"}})
nodes = [
 node("Laptop request form", "n8n-nodes-base.formTrigger", 2.2, [0, 0], {"formTitle": "Request a laptop", "path": "laptop-request",
   "formDescription": "Your manager will be asked to approve it.", "responseMode": "onReceived",
   "formFields": {"values": [
     {"fieldLabel": "Your username", "requiredField": True, "placeholder": "first.last"},
     {"fieldLabel": "Laptop", "fieldType": "dropdown", "requiredField": True, "fieldOptions": {"values": [{"option": "Standard 14in"}, {"option": "Developer 16in"}]}},
     {"fieldLabel": "Why do you need it?", "fieldType": "textarea", "requiredField": True}]}, "options": {}}, webhookId="laptop-request"),
 node("Find manager", "n8n-nodes-base.code", 2, [220, 0], {"jsCode": MANAGERS}),
 mail("Ask manager", [440, 0], "={{ $json.manager_email }}", "=Approve a laptop for {{ $json.requester }}?",
      "={{ $json.requester }} asked for a {{ $json.laptop }}.\nReason: {{ $json.reason }}\n\nApprove: {{ $execution.resumeUrl }}&decision=approve\nReject:  {{ $execution.resumeUrl }}&decision=reject\n\nNo answer in " + WAIT + " sends it to IT."),
 node("Wait for answer", "n8n-nodes-base.wait", 1.1, [660, 0], {"resume": "webhook", "httpMethod": "GET", "responseMode": "onReceived",
   "limitWaitTime": True, "limitType": "afterTimeInterval", "resumeAmount": amount, "resumeUnit": unit, "options": {}}, webhookId="laptop-approval"),
 node("Decision?", "n8n-nodes-base.switch", 3.2, [880, 0], {"rules": {"values": [
   {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 2}, "combinator": "and",
     "conditions": [{"leftValue": "={{ $json.query?.decision }}", "rightValue": "approve", "operator": {"type": "string", "operation": "equals"}}]}, "renameOutput": True, "outputKey": "approved"},
   {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 2}, "combinator": "and",
     "conditions": [{"leftValue": "={{ $json.query?.decision }}", "rightValue": "reject", "operator": {"type": "string", "operation": "equals"}}]}, "renameOutput": True, "outputKey": "rejected"}]},
   "options": {"fallbackOutput": "extra", "renameFallbackOutput": "no answer"}}),
 node("Create ticket", "n8n-nodes-base.httpRequest", 4.2, [1100, -160], {"method": "POST", "url": "http://localhost:8200/tickets",
   "authentication": "genericCredentialType", "genericAuthType": "oAuth2Api", "sendBody": True, "specifyBody": "json",
   "jsonBody": "={{ JSON.stringify({ title: 'Issue laptop: ' + $('Find manager').item.json.laptop, requester: $('Find manager').item.json.requester, priority: 'normal', description: 'Approved by ' + $('Find manager').item.json.manager + '. Reason: ' + $('Find manager').item.json.reason }) }}",
   "options": {}}, credentials={"oAuth2Api": {"id": cred["helpdesk"], "name": "Help desk (integration)"}}, retryOnFail=True, maxTries=3, waitBetweenTries=2000),
 mail("Tell requester: approved", [1320, -160], "={{ $('Find manager').item.json.requester_email }}", "Your laptop request was approved",
      "=Approved by {{ $('Find manager').item.json.manager }}. IT ticket: HD-{{ $json.id }}."),
 mail("Tell requester: rejected", [1100, 0], "={{ $('Find manager').item.json.requester_email }}", "Your laptop request was not approved",
      "={{ $('Find manager').item.json.manager }} did not approve it. Please talk to them."),
 mail("Escalate to IT", [1100, 160], "it-ops@larkfield.example", "=No answer: laptop for {{ $('Find manager').item.json.requester }}",
      "={{ $('Find manager').item.json.manager }} didn't answer in " + WAIT + ". Please follow up."),
]
c = lambda a, b: {"node": b, "type": "main", "index": 0}
connections = {"Laptop request form": {"main": [[c(0, "Find manager")]]}, "Find manager": {"main": [[c(0, "Ask manager")]]},
  "Ask manager": {"main": [[c(0, "Wait for answer")]]}, "Wait for answer": {"main": [[c(0, "Decision?")]]},
  "Decision?": {"main": [[c(0, "Create ticket")], [c(0, "Tell requester: rejected")], [c(0, "Escalate to IT")]]},
  "Create ticket": {"main": [[c(0, "Tell requester: approved")]]}}
wf = {"name": "Laptop request", "nodes": nodes, "connections": connections, "settings": {"executionOrder": "v1", "saveDataSuccessExecution": "all"}}
json.dump(wf, open("laptop-request.json", "w"), indent=1)
existing = [w for w in call("GET", "/workflows")["data"] if w["name"] == wf["name"]]
if existing:
    wid = existing[0]["id"]; call("POST", f"/workflows/{wid}/deactivate"); call("PUT", f"/workflows/{wid}", json=wf)
else:
    wid = call("POST", "/workflows", json=wf)["id"]
call("POST", f"/workflows/{wid}/activate")
print(f"workflow {wid} active: form at http://localhost:5678/form/laptop-request (manager has {WAIT})")
