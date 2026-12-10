"""Larkfield team chat (fictional): channels and messages, for the automation labs.

  uvicorn chat:app --port 8300
Auth: Authorization: Bearer <bot token> (CHAT_BOT_TOKEN). Posting accepts an Idempotency-Key header:
the same key within 24 h returns the first message instead of posting again.
Web view: GET /c/{channel} shows the channel as a simple page.
"""
import os, sqlite3, datetime, html
from fastapi import FastAPI, HTTPException, Header, Depends
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

DB = os.environ.get("CHAT_DB", "/srv/auto-lab/data/chat.db")
TOKEN = os.environ.get("CHAT_BOT_TOKEN", "")
BASE = os.environ.get("CHAT_PUBLIC_URL", "http://localhost:8300")
CHANNELS = ["helpdesk-urgent", "it-ops", "general"]
app = FastAPI(title="Larkfield chat (fictional)")
faults = {"fail_next": 0, "status": 503}

def db():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
    c.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, channel TEXT, author TEXT, text TEXT, idem TEXT UNIQUE, created TEXT)")
    return c

def auth(authorization: str = Header(default="")):
    if not TOKEN or authorization != f"Bearer {TOKEN}": raise HTTPException(401, "missing or wrong token")

class Msg(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    author: str = "automation-bot"

def out(r): return {**dict(r), "url": f"{BASE}/c/{r['channel']}#m{r['id']}"}

@app.post("/api/channels/{channel}/messages", status_code=201)
def post(channel: str, m: Msg, idempotency_key: str | None = Header(default=None), _=Depends(auth)):
    if channel not in CHANNELS: raise HTTPException(404, f"no channel {channel}")
    if faults["fail_next"] > 0:
        faults["fail_next"] -= 1; raise HTTPException(faults["status"], "chat temporarily unavailable (lab fault)")
    with db() as c:
        if idempotency_key:
            r = c.execute("SELECT * FROM messages WHERE idem=?", (idempotency_key,)).fetchone()
            if r: return out(r)
        cur = c.execute("INSERT INTO messages (channel, author, text, idem, created) VALUES (?,?,?,?,?)",
                        (channel, m.author, m.text, idempotency_key, datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")))
        return out(c.execute("SELECT * FROM messages WHERE id=?", (cur.lastrowid,)).fetchone())

@app.get("/api/channels/{channel}/messages")
def history(channel: str, _=Depends(auth)):
    with db() as c:
        return [out(r) for r in c.execute("SELECT * FROM messages WHERE channel=? ORDER BY id", (channel,))]

@app.get("/c/{channel}", response_class=HTMLResponse)
def page(channel: str):
    with db() as c:
        rows = c.execute("SELECT * FROM messages WHERE channel=? ORDER BY id", (channel,)).fetchall()
    items = "".join(f'<div class="m" id="m{r["id"]}"><b>{html.escape(r["author"])}</b> <span>{r["created"][11:16]}</span><p>{html.escape(r["text"]).replace(chr(10), "<br>")}</p></div>' for r in rows)
    return f"""<!doctype html><meta charset=utf-8><title>#{channel}</title><style>body{{font:15px system-ui;margin:0;background:#f4f5f7}}
header{{background:#3f0e40;color:#fff;padding:12px 20px;font-weight:600}}.m{{background:#fff;margin:10px 20px;padding:10px 14px;border-radius:6px}}
.m span{{color:#888;font-size:12px}}.m p{{margin:4px 0 0}}</style><header># {channel}</header>{items or '<p style="margin:20px">No messages yet.</p>'}"""

@app.post("/_lab/faults")
def set_faults(f: dict): faults.update(f); return faults

@app.post("/_lab/reset")
def reset():
    with db() as c: c.execute("DELETE FROM messages")
    return {"reset": True}
