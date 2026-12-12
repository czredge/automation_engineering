"""Approval gate for the assistant's write actions. Nothing it proposes changes a ticket until a person approves it in chat.
  POST /request         (internal) a change set: actions + evidence -> posted to #it-ops with approve / reject links
  GET  /a/{id}?d=approve|reject&by=<person>&sig=...   the person's decision (links are signed, one per approver)
Change sets expire after APPROVAL_MINUTES without an answer: nothing happens, and chat is told."""
import hashlib, hmac, json, os, sqlite3, threading, time, uuid, requests
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import PlainTextResponse
from larkfield import HelpDesk
from tools import do_write
SECRET = open("/srv/auto-lab/secrets/approvals-secret").read().strip().encode()
CHAT = "http://localhost:8300/api/channels/it-ops/messages"; CHAT_H = {"Authorization": "Bearer " + open("/srv/auto-lab/secrets/chat-bot-token").read().strip()}
APPROVERS = ["ana.ruiz", "dana.kim"]                    # who may approve the assistant's changes
MINUTES = float(os.environ.get("APPROVAL_MINUTES", "15"))
writer = HelpDesk("ai-assistant", "tickets:read tickets:update")   # the only place that can write, and only after approval
app = FastAPI(title="assistant approvals")
def db():
    c = sqlite3.connect("approvals.db", isolation_level=None)
    c.execute("CREATE TABLE IF NOT EXISTS sets (id TEXT PRIMARY KEY, created REAL, run TEXT, actions TEXT, evidence TEXT, status TEXT, decided_by TEXT, decided_at REAL, result TEXT)")
    return c
sign = lambda sid, d, by: hmac.new(SECRET, f"{sid}|{d}|{by}".encode(), hashlib.sha256).hexdigest()[:32]
say = lambda text: requests.post(CHAT, json={"author": "ai-assistant", "text": text}, headers=CHAT_H, timeout=10)

@app.post("/request")
def request(body: dict, x_internal_token: str = Header(default="")):
    if not hmac.compare_digest(x_internal_token, SECRET.decode()): raise HTTPException(401, "internal only")
    sid = "A-" + uuid.uuid4().hex[:5]
    approvers = [a for a in body.get("approvers", APPROVERS) if a]          # e.g. the owners of the group being changed
    db().execute("INSERT INTO sets VALUES (?,?,?,?,?, 'pending', NULL, NULL, NULL)", (sid, time.time(), body["run"], json.dumps(body["actions"]), json.dumps({**body["evidence"], "approvers": approvers})))
    ev = body["evidence"]; lines = [f"Approval {sid}: the assistant wants to change HD-{ev['ticket']['id']} \"{ev['ticket']['title']}\" (requested by {ev['ticket']['requester']}, now {ev['ticket']['status']})"]
    lines += [f"  {i}. {a['tool']}: " + ", ".join(f"{k}={v!r}" for k, v in a["args"].items() if k != "ticket_id") for i, a in enumerate(body["actions"], 1)]
    lines += [f"  evidence: {ev.get('source', 'no article')}", f"  expires in {MINUTES:g} min; nothing happens without an answer"]
    for by in approvers:
        lines.append(f"  {by}: approve http://localhost:8900/a/{sid}?d=approve&by={by}&sig={sign(sid, 'approve', by)}  reject http://localhost:8900/a/{sid}?d=reject&by={by}&sig={sign(sid, 'reject', by)}")
    say("\n".join(lines)); return {"id": sid, "status": "pending"}

@app.get("/a/{sid}", response_class=PlainTextResponse)
def decide(sid: str, d: str, by: str, sig: str):
    c = db(); row = c.execute("SELECT status, actions, created, evidence FROM sets WHERE id=?", (sid,)).fetchone()
    allowed = json.loads(row[3]).get("approvers", APPROVERS) if row else APPROVERS
    if by not in allowed or not hmac.compare_digest(sig, sign(sid, d, by)): raise HTTPException(403, "not a valid approval link")
    if not row: raise HTTPException(404, "no such approval")
    if row[0] != "pending": raise HTTPException(409, f"already {row[0]}")
    if time.time() - row[2] > MINUTES * 60: raise HTTPException(410, "expired")
    if d == "reject":
        c.execute("UPDATE sets SET status='rejected', decided_by=?, decided_at=? WHERE id=?", (by, time.time(), sid)); say(f"{sid} rejected by {by}: nothing changed"); return f"{sid} rejected"
    results = []
    for a in json.loads(row[1]):
        try: results.append(do_write(writer, a["tool"], a["args"], sid=sid, by=by))
        except Exception as e:          # stop at the first failure, say exactly what was and wasn't done
            c.execute("UPDATE sets SET status='failed', decided_by=?, decided_at=?, result=? WHERE id=?", (by, time.time(), json.dumps(results + [str(e)[:300]])[:2000], sid))
            say(f"{sid} approved by {by}, but FAILED at {a['tool']}: {str(e)[:160]}. Done before the failure: {len(results)} of {len(json.loads(row[1]))}. Nothing else was changed; it needs a person.")
            raise HTTPException(502, f"{sid} failed at {a['tool']}: {str(e)[:160]}")
    c.execute("UPDATE sets SET status='approved', decided_by=?, decided_at=?, result=? WHERE id=?", (by, time.time(), json.dumps(results)[:2000], sid))
    say(f"{sid} approved by {by}: {len(results)} change(s) made"); return f"{sid} approved: {len(results)} change(s) made"

def expire():
    while True:
        c = db()
        for (sid,) in c.execute("SELECT id FROM sets WHERE status='pending' AND created < ?", (time.time() - MINUTES * 60,)).fetchall():
            c.execute("UPDATE sets SET status='expired', decided_at=? WHERE id=?", (time.time(), sid)); say(f"{sid} expired after {MINUTES:g} min with no answer: nothing changed")
        time.sleep(10)
threading.Thread(target=expire, daemon=True).start()
