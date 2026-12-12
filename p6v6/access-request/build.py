"""Build the 'Access request' workflow as JSON (nothing is deployed here: see deploy.py).
python access-request/build.py > workflows/access-request.json"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from n8n_api import call
HERE = os.path.dirname(os.path.abspath(__file__))
cred = json.load(open(os.path.join(HERE, "..", "cred-ids.json")))
if "rabbitmq" not in cred:
    cred["rabbitmq"] = call("POST", "/credentials", json={"name": "RabbitMQ (n8n user)", "type": "rabbitmq", "data": {"hostname": "localhost", "port": 5672,
        "username": "n8n", "password": open("/srv/auto-lab/secrets/rabbitmq-n8n").read().strip(), "vhost": "/", "ssl": False, "passwordless": True,
        "ca": "", "cert": "", "key": "", "passphrase": ""}})["id"]
    json.dump(cred, open("cred-ids.json", "w"))
WAIT = sys.argv[1] if len(sys.argv) > 1 else "3d"
amount, unit = int(WAIT[:-1]), {"m": "minutes", "h": "hours", "d": "days"}[WAIT[-1]]
R = "$('Prepare request').item.json"
def node(name, typ, ver, pos, params, **extra): return {"name": name, "type": typ, "typeVersion": ver, "position": pos, "parameters": params, **extra}
def audit(name, pos, action, actor, detail):
    msg = "={{ JSON.stringify({ at: $now.toUTC().toFormat(\"yyyy-MM-dd'T'HH:mm:ss'Z'\"), request_id: " + R + ".request_id, action: '" + action + "', actor: " + actor + ", detail: " + detail + " }) }}"
    return node(name, "n8n-nodes-base.rabbitmq", 1.1, pos, {"operation": "sendMessage", "mode": "exchange", "exchange": "access", "exchangeType": "direct", "routingKey": "audit", "sendInputData": False, "message": msg, "options": {"durable": True}},
                credentials={"rabbitmq": {"id": cred["rabbitmq"], "name": "RabbitMQ (n8n user)"}})
def mail(name, pos, to, subject, text):
    return node(name, "n8n-nodes-base.emailSend", 2.1, pos, {"fromEmail": "it-automation@larkfield.example", "toEmail": to, "subject": subject, "emailFormat": "text", "text": text, "options": {}},
                credentials={"smtp": {"id": cred["smtp"], "name": "Lab mail (Mailpit)"}})
cond = lambda v, out: {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 2}, "combinator": "and",
    "conditions": [{"leftValue": "={{ $json.query?.decision }}", "rightValue": v, "operator": {"type": "string", "operation": "equals"}}]}, "renameOutput": True, "outputKey": out}
nodes = [
 node("Request access", "n8n-nodes-base.formTrigger", 2.2, [0, 0], {"formTitle": "Request access", "path": "access-request", "responseMode": "onReceived",
   "formDescription": "Your manager approves it; IT's automation grants it.", "formFields": {"values": [
     {"fieldLabel": "Your username", "requiredField": True, "placeholder": "first.last"},
     {"fieldLabel": "Access", "fieldType": "dropdown", "requiredField": True, "fieldOptions": {"values": [{"option": g} for g in ("vpn-users", "finance", "sales", "warehouse")]}},
     {"fieldLabel": "Why do you need it?", "fieldType": "textarea", "requiredField": True}]}, "options": {}}, webhookId="access-request"),
 node("Prepare request", "n8n-nodes-base.code", 2, [200, 0], {"jsCode": open(os.path.join(HERE, "prepare.js")).read()}),
 node("Refused?", "n8n-nodes-base.if", 2.2, [300, 0], {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 2}, "combinator": "and",
   "conditions": [{"leftValue": "={{ $json.refused }}", "rightValue": "", "operator": {"type": "string", "operation": "notEmpty", "singleValue": True}}]}, "options": {}}),
 audit("Audit: refused", [500, -200], "refused", "'workflow'", R + ".refused"),
 mail("Tell requester: refused", [700, -200], "={{ " + R + ".email }}", "=Access request {{ " + R + ".request_id }}: we can't take this one",
      "=Your request for {{ " + R + ".group }} access was not sent for approval: {{ " + R + ".refused }}.\nIf that looks wrong, reply to it-ops@larkfield.example."),
 audit("Audit: requested", [400, 0], "requested", R + ".username", R + ".group + ': ' + " + R + ".reason"),
 mail("Ask approver", [600, 0], "={{ " + R + ".manager_email }}", "=Approve {{ " + R + ".group }} access for {{ " + R + ".username }}? ({{ " + R + ".request_id }})",
      "={{ " + R + ".username }} asked for {{ " + R + ".group }} access.\nReason: {{ " + R + ".reason }}\n\nApprove: {{ $execution.resumeUrl }}&decision=approve\nReject:  {{ $execution.resumeUrl }}&decision=reject"),
 audit("Audit: approval asked", [800, 0], "approval asked", "'workflow'", R + ".manager"),
 node("Wait for approver", "n8n-nodes-base.wait", 1.1, [1000, 0], {"resume": "webhook", "httpMethod": "GET", "responseMode": "onReceived",
   "limitWaitTime": True, "limitType": "afterTimeInterval", "resumeAmount": amount, "resumeUnit": unit, "options": {}}, webhookId="access-approval"),
 node("Decision?", "n8n-nodes-base.switch", 3.2, [1200, 0], {"rules": {"values": [cond("approve", "approved"), cond("reject", "rejected")]},
   "options": {"fallbackOutput": "extra", "renameFallbackOutput": "no answer"}}),
 audit("Audit: approved", [1400, -200], "approved", R + ".manager", "''"),
 node("Sign approval", "n8n-nodes-base.code", 2, [1600, -200], {"jsCode": open(os.path.join(HERE, "sign.js")).read()}),
 node("To provisioning queue", "n8n-nodes-base.rabbitmq", 1.1, [1800, -200], {"operation": "sendMessage", "mode": "exchange", "exchange": "access", "exchangeType": "direct", "routingKey": "provision", "sendInputData": True, "options": {"durable": True}},
      credentials={"rabbitmq": {"id": cred["rabbitmq"], "name": "RabbitMQ (n8n user)"}}),
 audit("Audit: rejected", [1400, 0], "rejected", R + ".manager", "''"),
 mail("Tell requester: rejected", [1600, 0], "={{ " + R + ".email }}", "=Access request {{ " + R + ".request_id }} not approved",
      "={{ " + R + ".manager }} did not approve {{ " + R + ".group }} access. Please talk to them."),
 audit("Audit: no answer", [1400, 200], "escalated", "'workflow'", "'no answer in " + WAIT + "'"),
 mail("Escalate to IT", [1600, 200], "it-ops@larkfield.example", "=No answer: {{ " + R + ".request_id }}",
      "={{ " + R + ".manager }} didn't answer in " + WAIT + " about {{ " + R + ".group }} access for {{ " + R + ".username }}."),
]
c = lambda b: {"node": b, "type": "main", "index": 0}
seq = ["Request access", "Prepare request", "Audit: requested", "Ask approver", "Audit: approval asked", "Wait for approver", "Decision?"]
connections = {a: {"main": [[c(b)]]} for a, b in zip(seq, seq[1:])}
connections["Prepare request"] = {"main": [[c("Refused?")]]}
connections["Refused?"] = {"main": [[c("Audit: refused")], [c("Audit: requested")]]}     # true: refused; false: on to the approver
connections["Audit: refused"] = {"main": [[c("Tell requester: refused")]]}
connections["Decision?"] = {"main": [[c("Audit: approved")], [c("Audit: rejected")], [c("Audit: no answer")]]}
for a, b in [("Audit: approved", "Sign approval"), ("Sign approval", "To provisioning queue"), ("Audit: rejected", "Tell requester: rejected"), ("Audit: no answer", "Escalate to IT")]:
    connections[a] = {"main": [[c(b)]]}
errors = [w for w in call("GET", "/workflows")["data"] if w["name"] == "Workflow errors"]
wf = {"name": "Access request", "nodes": nodes, "connections": connections,
      "settings": {"executionOrder": "v1", "saveDataSuccessExecution": "all", **({"errorWorkflow": errors[0]["id"]} if errors else {})}}
print(json.dumps(wf, indent=1, sort_keys=True))
