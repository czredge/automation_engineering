"""Prove least privilege for the access process: each identity tries what it must NOT be able to do.
Every line should say 'refused'. python prove.py"""
import os, json, warnings, requests, pika
warnings.simplefilter("ignore")
S = "/srv/auto-lab/secrets/"
def broker_login(container):
    env = json.loads(os.popen(f"docker inspect {container} --format '{{{{json .Config.Env}}}}'").read() or "[]")
    user = next((e.split("=", 1)[1] for e in env if e.startswith("AMQP_USER=")), None)
    return (user, open(S + "rabbitmq-" + user).read().strip()) if user else ("guest", "guest")
def try_broker(who, user, pw, what, action):
    try:
        conn = pika.BlockingConnection(pika.ConnectionParameters("localhost", credentials=pika.PlainCredentials(user, pw))); ch = conn.channel()
        action(ch); conn.close(); print(f"ALLOWED  {who:<12} ({user}) {what}   <-- should be refused"); return 1
    except pika.exceptions.ChannelClosedByBroker as e:
        if e.reply_code != 403: raise                      # only "access refused" counts as refused
        print(f"refused  {who:<12} ({user}) {what}"); return 0
bad = 0
prov, aud = broker_login("access-provisioner-1"), broker_login("access-auditor-1")
bad += try_broker("provisioner", *prov, "read the audit queue", lambda ch: ch.basic_get("access.audit"))
bad += try_broker("provisioner", *prov, "create a queue", lambda ch: ch.queue_declare("access.probe", exclusive=True))
bad += try_broker("auditor", *aud, "publish to the access exchange", lambda ch: (ch.confirm_delivery(), ch.basic_publish("access", "probe-nobody-listens", b"{}"), ch.queue_declare("access.audit", passive=True)))
bad += try_broker("n8n", "n8n", open(S + "rabbitmq-n8n").read().strip(), "read approvals", lambda ch: ch.basic_get("access.provision"))
bad += try_broker("monitor", "monitor", open(S + "rabbitmq-monitor").read().strip(), "read approvals", lambda ch: ch.basic_get("access.provision"))
r = requests.put("http://localhost:8100/users/aisha.bello/groups/it", headers={"Authorization": "Bearer " + open(S + "dir-svc-provisioner").read().strip()})
print(f"{'refused' if r.status_code == 403 else 'ALLOWED'}  {'provisioner':<12} (svc-provisioner) add someone to the 'it' group" + ("" if r.status_code == 403 else "   <-- should be refused")); bad += r.status_code != 403
print(f"\n{bad} identity/action pair(s) allowed that shouldn't be")
