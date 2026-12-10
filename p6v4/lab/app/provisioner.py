"""Provisioner: grants approved access. It trusts nothing it can't verify.

- every message must carry the approval signature (HMAC of the approval, with a secret only the approval workflow has)
- only enabled accounts get access, even if someone approved it
- adding a user to a group is a PUT: safe to repeat
- directory errors: wait and requeue; after 5 tries: dead letter
- every action goes to the audit queue
"""
import hmac, hashlib, json, os, smtplib, time, requests
from email.message import EmailMessage
from access_mq import connect, audit, run
CONFIG = lambda k, d: os.environ.get(k, d)
SECRET = open(CONFIG("APPROVAL_SECRET_FILE", "/srv/auto-lab/secrets/access-approval-secret")).read().strip().encode()
TOKEN = open(CONFIG("DIRECTORY_TOKEN_FILE", "/srv/auto-lab/secrets/dir-svc-provisioner")).read().strip()
DIRECTORY = CONFIG("DIRECTORY_URL", "http://localhost:8100")
SMTP = (CONFIG("SMTP_HOST", "localhost"), int(CONFIG("SMTP_PORT", "1025")))
FIELDS = ("request_id", "username", "group", "approved_by", "approved_at")

def handle(ch, method, props, body):
    m = json.loads(body); rid = m.get("request_id", "?")
    signed = json.dumps({k: m.get(k) for k in FIELDS}, separators=(",", ":"), sort_keys=True).encode()
    expected = hmac.new(SECRET, signed, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, m.get("signature", "")):
        audit(ch, rid, "REFUSED", "provisioner", f"no valid approval signature for {m.get('username')} -> {m.get('group')}")
        ch.basic_reject(method.delivery_tag, requeue=False); print(f"{rid}: REFUSED (no valid approval)", flush=True); return
    tries = (props.headers or {}).get("tries", 0) + 1
    H = {"Authorization": f"Bearer {TOKEN}", "X-On-Behalf-Of": m.get("approved_by") or "", "X-Request-Id": rid, "X-Reason": f"access request: {m.get('group')} for {m.get('username')}"}
    r = requests.get(f"{DIRECTORY}/users/{m['username']}", headers=H, timeout=10)
    if r.status_code < 500 and r.status_code != 429 and (r.status_code == 404 or not r.json().get("enabled")):
        audit(ch, rid, "REFUSED", "provisioner", f"{m['username']} is {'not in the directory' if r.status_code == 404 else 'disabled'}")
        ch.basic_reject(method.delivery_tag, requeue=False); print(f"{rid}: REFUSED ({m['username']} not an active account)", flush=True); return
    if r.status_code < 500 and r.status_code != 429:
        r = requests.put(f"{DIRECTORY}/users/{m['username']}/groups/{m['group']}", headers=H, timeout=10)
    if r.status_code >= 500 or r.status_code == 429:
        audit(ch, rid, "retry", "provisioner", f"directory {r.status_code}, try {tries}")
        if tries >= 5:
            ch.basic_reject(method.delivery_tag, requeue=False); print(f"{rid}: dead letter after {tries} tries", flush=True); return
        time.sleep(2 * tries)
        ch.basic_publish("access", "provision", body, props.__class__(delivery_mode=2, headers={"tries": tries}))
        ch.basic_ack(method.delivery_tag); print(f"{rid}: directory {r.status_code}, requeued (try {tries})", flush=True); return
    if r.status_code >= 400:
        audit(ch, rid, "failed", "provisioner", f"directory said {r.status_code}: {r.text[:80]}")
        ch.basic_reject(method.delivery_tag, requeue=False); print(f"{rid}: failed, directory {r.status_code}", flush=True); return
    audit(ch, rid, "provisioned", "provisioner", f"{m['username']} added to {m['group']}")
    msg = EmailMessage(); msg["From"] = "it-automation@larkfield.example"; msg["To"] = f"{m['username']}@larkfield.example"
    msg["Subject"] = f"Access granted: {m['group']}"; msg.set_content(f"You now have {m['group']} access, approved by {m['approved_by']}. Request {rid}.")
    with smtplib.SMTP(*SMTP) as s: s.send_message(msg)
    audit(ch, rid, "notified", "provisioner", f"email to {m['username']}")
    ch.basic_ack(method.delivery_tag); print(f"{rid}: {m['username']} added to {m['group']}; notified", flush=True)

conn, ch = connect(); ch.basic_qos(prefetch_count=1)
ch.basic_consume("access.provision", handle); run(conn, CONFIG("HEARTBEAT_FILE", "/tmp/provisioner.alive"))
