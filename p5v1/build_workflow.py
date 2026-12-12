"""Create (or replace) the 'Ticket to chat' workflow in n8n through its API. The workflow is also saved as ticket-to-chat.json."""
import json, sys
from n8n_api import call
cred = json.load(open("cred-ids.json"))
SIGNATURE_CODE = open(sys.argv[1] if len(sys.argv) > 1 else "check_signature.js").read()

nodes = [
 {"name": "Ticket created", "type": "n8n-nodes-base.webhook", "typeVersion": 2, "position": [0, 0], "webhookId": "ticket-created",
  "parameters": {"httpMethod": "POST", "path": "ticket-created", "responseMode": "onReceived", "options": {"rawBody": True}}},
 {"name": "Check signature", "type": "n8n-nodes-base.code", "typeVersion": 2, "position": [220, 0], "parameters": {"jsCode": SIGNATURE_CODE}},
 {"name": "High or urgent?", "type": "n8n-nodes-base.if", "typeVersion": 2.2, "position": [440, 0], "parameters": {
   "conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "strict", "version": 2}, "combinator": "or", "conditions": [
     {"id": "c1", "leftValue": "={{ $json.priority }}", "rightValue": "high", "operator": {"type": "string", "operation": "equals"}},
     {"id": "c2", "leftValue": "={{ $json.priority }}", "rightValue": "urgent", "operator": {"type": "string", "operation": "equals"}}]},
   "options": {}}},
 {"name": "Post to chat", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": [680, -100],
  "retryOnFail": True, "maxTries": 3, "waitBetweenTries": 2000,
  "credentials": {"httpHeaderAuth": {"id": cred["chat"], "name": "Chat bot token"}},
  "parameters": {"method": "POST", "url": "http://localhost:8300/api/channels/helpdesk-urgent/messages",
   "authentication": "genericCredentialType", "genericAuthType": "httpHeaderAuth",
   "sendHeaders": True, "headerParameters": {"parameters": [{"name": "Idempotency-Key", "value": "=ticket-{{ $json.id }}-created"}]},
   "sendBody": True, "specifyBody": "json",
   "jsonBody": "={{ JSON.stringify({ author: 'helpdesk-bot', text: '[' + $json.priority.toUpperCase() + '] HD-' + $json.id + ': ' + $json.title + '\\nRequester: ' + $json.requester + '\\nTicket: http://localhost:8200/tickets/' + $json.id }) }}",
   "options": {"timeout": 10000}}},
 {"name": "Link back on ticket", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": [900, -100],
  "retryOnFail": True, "maxTries": 3, "waitBetweenTries": 2000,
  "credentials": {"oAuth2Api": {"id": cred["helpdesk"], "name": "Help desk (integration)"}},
  "parameters": {"method": "PATCH", "url": "=http://localhost:8200/tickets/{{ $('Check signature').item.json.id }}",
   "authentication": "genericCredentialType", "genericAuthType": "oAuth2Api",
   "sendBody": True, "specifyBody": "json", "jsonBody": "={{ JSON.stringify({ chat_url: $json.url }) }}", "options": {"timeout": 10000}}},
]
connections = {
 "Ticket created": {"main": [[{"node": "Check signature", "type": "main", "index": 0}]]},
 "Check signature": {"main": [[{"node": "High or urgent?", "type": "main", "index": 0}]]},
 "High or urgent?": {"main": [[{"node": "Post to chat", "type": "main", "index": 0}], []]},
 "Post to chat": {"main": [[{"node": "Link back on ticket", "type": "main", "index": 0}]]},
}
wf = {"name": "Ticket to chat", "nodes": nodes, "connections": connections, "settings": {"executionOrder": "v1", "saveDataSuccessExecution": "all", "saveDataErrorExecution": "all"}}
json.dump(wf, open("ticket-to-chat.json", "w"), indent=1)
existing = [w for w in call("GET", "/workflows")["data"] if w["name"] == wf["name"]]
if existing:
    wid = existing[0]["id"]; call("POST", f"/workflows/{wid}/deactivate"); call("PUT", f"/workflows/{wid}", json=wf)
else:
    wid = call("POST", "/workflows", json=wf)["id"]
call("POST", f"/workflows/{wid}/activate")
print(f"workflow {wid} active: POST http://localhost:5678/webhook/ticket-created")
