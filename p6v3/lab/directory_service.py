"""Larkfield Supply directory (fictional): users and groups, for the automation labs.

Run:  uvicorn directory:app --port 8100
Auth: every request needs  Authorization: Bearer <token>.
  Service accounts: DIRECTORY_ACCOUNTS file, {"name": {"sha256": "<hash of the token>", "perms": [...], "enabled": true}}, managed with dir-accounts.
  Permissions: users:read users:create users:update groups:read groups:add groups:remove; groups:add:<group> / groups:remove:<group> for one group; * for all.
  The old shared token (DIRECTORY_TOKEN) still works, as the account "shared-token" with *, until it's removed.
Lab faults: POST /_lab/faults {"fail_after": 5, "fail_next": 3, "status": 503}: 5 writes succeed, then the next 3 fail.
"""
import os, sqlite3, datetime, json, hashlib, contextvars
from fastapi import FastAPI, HTTPException, Header, Response, Depends, Request
from pydantic import BaseModel, Field

DB = os.environ.get("DIRECTORY_DB", "/srv/auto-lab/data/directory.db")
TOKEN = os.environ.get("DIRECTORY_TOKEN", "")
ACCOUNTS = os.environ.get("DIRECTORY_ACCOUNTS", "/srv/auto-lab/data/directory-accounts.json")
GROUPS = ["all-staff", "sales", "warehouse", "finance", "it", "managers", "vpn-users"]
app = FastAPI(title="Larkfield directory (fictional)")
faults = {"fail_after": 0, "fail_next": 0, "status": 503}

def db():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
    c.execute("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, display_name TEXT, department TEXT, email TEXT, enabled INTEGER DEFAULT 1, created TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS members (username TEXT, grp TEXT, PRIMARY KEY (username, grp))")
    c.execute("CREATE TABLE IF NOT EXISTS log (at TEXT, caller TEXT, action TEXT, target TEXT, result INTEGER)")
    cols = [r[1] for r in c.execute("PRAGMA table_info(log)")]
    for col in ("on_behalf_of", "request_id", "reason", "change"):
        if col not in cols: c.execute(f"ALTER TABLE log ADD COLUMN {col} TEXT")
    return c

def account(authorization):
    tok = authorization.removeprefix("Bearer ")
    if TOKEN and authorization == f"Bearer {TOKEN}": return "shared-token", ["*"]
    h = hashlib.sha256(tok.encode()).hexdigest()
    accounts = json.load(open(ACCOUNTS)) if os.path.exists(ACCOUNTS) else {}
    for name, a in accounts.items():
        if a["sha256"] == h and a.get("enabled", True): return name, a["perms"]
    raise HTTPException(401, "missing or wrong token")

def need(perm):
    """Dependency: the caller's account must have perm (or perm:<group> for the group in the path, or *)."""
    def check(request: Request, authorization: str = Header(default="")):
        name, perms = account(authorization)
        group = request.path_params.get("group")
        if "*" in perms or perm in perms or (group and f"{perm}:{group}" in perms):
            return name
        with db() as c:
            log(c, name, f"DENIED {perm}", request.url.path, 403)
        raise HTTPException(403, f"account {name} lacks {perm}" + (f" for {group}" if group else ""))
    return check

@app.get("/me")
def me(authorization: str = Header(default="")):
    name, perms = account(authorization)
    return {"account": name, "perms": perms}

def write_fault():
    if faults["fail_after"] > 0:          # let this many writes through first
        faults["fail_after"] -= 1
        return
    if faults["fail_next"] > 0:
        faults["fail_next"] -= 1
        raise HTTPException(faults["status"], "directory temporarily unavailable (lab fault)")

CTX = contextvars.ContextVar("ctx", default={})

@app.middleware("http")
async def context(request: Request, call_next):
    """Callers say why they're making a change: X-On-Behalf-Of (the person or system it's for), X-Request-Id (the ticket, request or event), X-Reason."""
    h = request.headers
    CTX.set({"on_behalf_of": h.get("x-on-behalf-of"), "request_id": h.get("x-request-id"), "reason": h.get("x-reason")})
    return await call_next(request)

def log(c, caller, action, target, result, change=None):
    x = CTX.get()
    c.execute("INSERT INTO log (at, caller, action, target, result, on_behalf_of, request_id, reason, change) VALUES (?,?,?,?,?,?,?,?,?)",
              (datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), caller, action, target, result,
               x.get("on_behalf_of"), x.get("request_id"), x.get("reason"), json.dumps(change) if change else None))

class NewUser(BaseModel):
    username: str = Field(pattern=r"^[a-z][a-z0-9.\-]{1,30}$")
    display_name: str
    department: str
    email: str

class Patch(BaseModel):
    enabled: bool | None = None
    department: str | None = None

def user_out(c, r):
    groups = [g["grp"] for g in c.execute("SELECT grp FROM members WHERE username=? ORDER BY grp", (r["username"],))]
    return {**dict(r), "enabled": bool(r["enabled"]), "groups": groups}

@app.post("/users", status_code=201)
def create_user(u: NewUser, who=Depends(need("users:create"))):
    write_fault()
    with db() as c:
        exists = c.execute("SELECT 1 FROM users WHERE username=?", (u.username,)).fetchone()
        if exists: log(c, who, "create_user", u.username, 409)
    if exists: raise HTTPException(409, f"user {u.username} already exists")   # raised outside the transaction, so the log row is kept
    with db() as c:
        c.execute("INSERT INTO users (username, display_name, department, email, created) VALUES (?,?,?,?,?)",
                  (u.username, u.display_name, u.department, u.email, datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")))
        log(c, who, "create_user", u.username, 201, {"department": u.department})
        return user_out(c, c.execute("SELECT * FROM users WHERE username=?", (u.username,)).fetchone())

@app.get("/users")
def list_users(department: str | None = None, who=Depends(need("users:read"))):
    with db() as c:
        log(c, who, "list_users", department or "*", 200)
        q, a = ("SELECT * FROM users WHERE department=? ORDER BY username", (department,)) if department else ("SELECT * FROM users ORDER BY username", ())
        return [user_out(c, r) for r in c.execute(q, a)]

@app.get("/users/{username}")
def get_user(username: str, who=Depends(need("users:read"))):
    with db() as c:
        r = c.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()
        log(c, who, "get_user", username, 200 if r else 404)
        if not r: raise HTTPException(404, f"no user {username}")
        return user_out(c, r)

@app.patch("/users/{username}")
def patch_user(username: str, p: Patch, who=Depends(need("users:update"))):
    write_fault()
    with db() as c:
        before = c.execute("SELECT enabled, department FROM users WHERE username=?", (username,)).fetchone()
        if not before: raise HTTPException(404, f"no user {username}")
        change = {}
        if p.enabled is not None:
            c.execute("UPDATE users SET enabled=? WHERE username=?", (int(p.enabled), username)); change["enabled"] = [bool(before["enabled"]), p.enabled]
        if p.department is not None:
            c.execute("UPDATE users SET department=? WHERE username=?", (p.department, username)); change["department"] = [before["department"], p.department]
        log(c, who, "patch_user", username, 200, change)
        return user_out(c, c.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone())

@app.put("/users/{username}/groups/{group}", status_code=204)
def add_member(username: str, group: str, who=Depends(need("groups:add"))):
    write_fault()
    if group not in GROUPS: raise HTTPException(404, f"no group {group}")
    with db() as c:
        if not c.execute("SELECT 1 FROM users WHERE username=?", (username,)).fetchone(): raise HTTPException(404, f"no user {username}")
        n = c.execute("INSERT OR IGNORE INTO members VALUES (?,?)", (username, group)).rowcount
        log(c, who, "add_member", f"{username}:{group}", 204, {"member": [False, True]} if n else {"member": "already"})
    return Response(status_code=204)

@app.delete("/users/{username}/groups/{group}", status_code=204)
def remove_member(username: str, group: str, who=Depends(need("groups:remove"))):
    write_fault()
    with db() as c:
        n = c.execute("DELETE FROM members WHERE username=? AND grp=?", (username, group)).rowcount
        log(c, who, "remove_member", f"{username}:{group}", 204, {"member": [True, False]} if n else {"member": "already not"})
    return Response(status_code=204)

@app.get("/groups")
def groups(who=Depends(need("groups:read"))):
    with db() as c:
        log(c, who, "list_groups", "*", 200)
        return {g: [r["username"] for r in c.execute("SELECT username FROM members WHERE grp=? ORDER BY username", (g,))] for g in GROUPS}

@app.post("/_lab/faults")
def set_faults(f: dict):
    faults.update(f); return faults

@app.post("/_lab/reset")
def reset():
    with db() as c:
        c.execute("DELETE FROM users"); c.execute("DELETE FROM members"); c.execute("DELETE FROM log")
    return {"reset": True}
