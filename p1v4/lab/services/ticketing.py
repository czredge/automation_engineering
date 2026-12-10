"""Larkfield help desk (fictional): a ticketing API for the automation labs.

  uvicorn ticketing:app --port 8200
Auth: OAuth 2.0 client credentials. POST /oauth/token (form: grant_type=client_credentials, client_id, client_secret, scope)
      returns a bearer token valid for TOKEN_TTL seconds (default 300). Scopes: tickets:read, tickets:write.
Lists are paginated: GET /tickets?limit=50&cursor=<next_cursor>. Rate limit: RATE_PER_MIN requests per minute per client (429 + Retry-After).
Webhooks: POST /webhooks {url, secret} -> every new ticket is POSTed to url, signed with HMAC-SHA256 (X-Signature, X-Timestamp).
Lab faults: POST /_lab/faults {"fail_next": 2, "status": 503, "delay_ms": 0}.
"""
import os, json, time, hmac, hashlib, secrets, sqlite3, datetime, threading, base64, urllib.request
from fastapi import FastAPI, HTTPException, Header, Request, Form, Depends, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

DB = os.environ.get("TICKETING_DB", "/srv/auto-lab/data/ticketing.db")
CLIENTS = json.loads(os.environ.get("TICKETING_CLIENTS", "{}"))     # {"client_id": {"secret": "...", "scopes": ["tickets:read", ...]}}
TTL = int(os.environ.get("TOKEN_TTL", "300"))
RATE = int(os.environ.get("RATE_PER_MIN", "60"))
app = FastAPI(title="Larkfield help desk (fictional)")
tokens, hits, faults, hooks = {}, {}, {"fail_next": 0, "status": 503, "delay_ms": 0}, []
lock = threading.Lock()

def db():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
    c.execute("""CREATE TABLE IF NOT EXISTS tickets (id INTEGER PRIMARY KEY, title TEXT, description TEXT, requester TEXT,
                 priority TEXT, status TEXT, assignee TEXT, chat_url TEXT, created TEXT, updated TEXT)""")
    return c

def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

def auth(scope):
    def check(authorization: str = Header(default="")):
        tok = authorization.removeprefix("Bearer ")
        t = tokens.get(tok)
        if not t: raise HTTPException(401, "invalid token", headers={"WWW-Authenticate": "Bearer"})
        if t["exp"] < time.time(): raise HTTPException(401, "token expired", headers={"WWW-Authenticate": 'Bearer error="invalid_token"'})
        if scope not in t["scopes"]: raise HTTPException(403, f"missing scope {scope}")
        with lock:
            w = [x for x in hits.get(t["client"], []) if x > time.time() - 60]
            if len(w) >= RATE:
                raise HTTPException(429, "rate limit exceeded", headers={"Retry-After": str(int(61 - (time.time() - w[0])))})
            w.append(time.time()); hits[t["client"]] = w
        if faults["delay_ms"]: time.sleep(faults["delay_ms"] / 1000)
        if faults["fail_next"] > 0:
            faults["fail_next"] -= 1; raise HTTPException(faults["status"], "help desk temporarily unavailable (lab fault)")
        return t["client"]
    return check

@app.post("/oauth/token")
def token(grant_type: str = Form(...), client_id: str = Form(...), client_secret: str = Form(...), scope: str = Form("")):
    if grant_type != "client_credentials": raise HTTPException(400, "unsupported_grant_type")
    c = CLIENTS.get(client_id)
    if not c or not hmac.compare_digest(c["secret"], client_secret): raise HTTPException(401, "invalid_client")
    want = scope.split() or c["scopes"]
    if not set(want) <= set(c["scopes"]): raise HTTPException(400, f"invalid_scope: allowed {' '.join(c['scopes'])}")
    tok = secrets.token_urlsafe(24); tokens[tok] = {"client": client_id, "scopes": want, "exp": time.time() + TTL}
    return {"access_token": tok, "token_type": "Bearer", "expires_in": TTL, "scope": " ".join(want)}

class NewTicket(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = ""
    requester: str
    priority: str = Field(default="normal", pattern="^(low|normal|high|urgent)$")

class Patch(BaseModel):
    status: str | None = Field(default=None, pattern="^(open|in_progress|resolved|closed)$")
    assignee: str | None = None
    priority: str | None = Field(default=None, pattern="^(low|normal|high|urgent)$")
    chat_url: str | None = None

def out(r): return dict(r)

def fire(ticket):
    for h in list(hooks):
        body = json.dumps({"event": "ticket.created", "ticket": ticket}).encode()
        ts = str(int(time.time()))
        sig = hmac.new(h["secret"].encode(), ts.encode() + b"." + body, hashlib.sha256).hexdigest()
        req = urllib.request.Request(h["url"], data=body, headers={"Content-Type": "application/json", "X-Timestamp": ts, "X-Signature": "sha256=" + sig})
        threading.Thread(target=lambda: _send(req), daemon=True).start()

def _send(req):
    try: urllib.request.urlopen(req, timeout=5).read()
    except Exception: pass

@app.post("/tickets", status_code=201)
def create(t: NewTicket, who=Depends(auth("tickets:write"))):
    with db() as c:
        cur = c.execute("INSERT INTO tickets (title, description, requester, priority, status, created, updated) VALUES (?,?,?,?, 'open', ?, ?)",
                        (t.title, t.description, t.requester, t.priority, now(), now()))
        r = out(c.execute("SELECT * FROM tickets WHERE id=?", (cur.lastrowid,)).fetchone())
    fire(r); return r

@app.get("/tickets")
def list_tickets(limit: int = Query(50, ge=1, le=100), cursor: int = 0, status: str | None = None, who=Depends(auth("tickets:read"))):
    with db() as c:
        q, a = "SELECT * FROM tickets WHERE id > ?", [cursor]
        if status: q += " AND status = ?"; a.append(status)
        rows = [out(r) for r in c.execute(q + " ORDER BY id LIMIT ?", (*a, limit + 1))]
    more = len(rows) > limit; rows = rows[:limit]
    return {"items": rows, "next_cursor": rows[-1]["id"] if more else None}

@app.get("/tickets/{tid}")
def get_ticket(tid: int, who=Depends(auth("tickets:read"))):
    with db() as c:
        r = c.execute("SELECT * FROM tickets WHERE id=?", (tid,)).fetchone()
    if not r: raise HTTPException(404, f"no ticket {tid}")
    return out(r)

@app.patch("/tickets/{tid}")
def patch(tid: int, p: Patch, who=Depends(auth("tickets:write"))):
    with db() as c:
        if not c.execute("SELECT 1 FROM tickets WHERE id=?", (tid,)).fetchone(): raise HTTPException(404, f"no ticket {tid}")
        for k, v in p.model_dump(exclude_none=True).items():
            c.execute(f"UPDATE tickets SET {k}=?, updated=? WHERE id=?", (v, now(), tid))
        return out(c.execute("SELECT * FROM tickets WHERE id=?", (tid,)).fetchone())

@app.post("/webhooks", status_code=201)
def add_hook(h: dict, who=Depends(auth("tickets:write"))):
    hooks.append({"url": h["url"], "secret": h["secret"]}); return {"url": h["url"]}

@app.post("/_lab/faults")
def set_faults(f: dict): faults.update(f); return faults

@app.post("/_lab/reset")
def reset():
    with db() as c: c.execute("DELETE FROM tickets"); c.execute("DELETE FROM sqlite_sequence WHERE name='tickets'") if c.execute("SELECT name FROM sqlite_master WHERE name='sqlite_sequence'").fetchone() else None
    hooks.clear(); tokens.clear(); hits.clear(); return {"reset": True}
