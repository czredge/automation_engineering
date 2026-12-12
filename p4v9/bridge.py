"""Ticket-to-chat bridge (fictional Larkfield systems).

Webhook in -> verify -> queue -> worker posts high/urgent tickets to #helpdesk-urgent -> writes the chat link back to the ticket.

  uvicorn bridge:app --port 8400     receiver (answers 202 at once)
  python bridge.py worker            delivers queued tickets, retrying chat and help desk failures
  python bridge.py reconcile         polls the help desk from a checkpoint for tickets the webhooks missed
"""
import hmac, hashlib, json, logging, pathlib, sqlite3, sys, time, requests
from fastapi import FastAPI, Request, Header, HTTPException
from larkfield import HelpDesk, Chat

HERE = pathlib.Path(__file__).parent
SECRET = (HERE / "webhook-secret").read_bytes().strip()
TOLERANCE, MAX_TRIES = 300, 8
NOTIFY = {"high", "urgent"}
logging.basicConfig(format="%(asctime)s %(message)s", datefmt="%H:%M:%S", level=logging.INFO)
log = logging.getLogger("bridge")

def db():
    c = sqlite3.connect(HERE / "bridge.db", isolation_level=None)
    c.execute("""CREATE TABLE IF NOT EXISTS jobs (ticket INT PRIMARY KEY, body TEXT, state TEXT DEFAULT 'ready',
                 tries INT DEFAULT 0, next_try REAL DEFAULT 0, chat_url TEXT, last_error TEXT, source TEXT)""")
    c.execute("CREATE TABLE IF NOT EXISTS seen (signature TEXT PRIMARY KEY, at REAL)")
    c.execute("CREATE TABLE IF NOT EXISTS state (k TEXT PRIMARY KEY, v TEXT)")
    return c

def enqueue(c, t, source):
    if t["priority"] not in NOTIFY: return False
    return c.execute("INSERT OR IGNORE INTO jobs (ticket, body, source) VALUES (?, ?, ?)", (t["id"], json.dumps(t), source)).rowcount == 1

# ---- receiver ----
app = FastAPI(title="ticket-to-chat bridge")

@app.post("/hooks/tickets", status_code=202)
async def hook(request: Request, x_signature: str = Header(""), x_timestamp: str = Header("")):
    body = await request.body()
    expected = "sha256=" + hmac.new(SECRET, x_timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, x_signature):
        log.info("REJECTED bad signature"); raise HTTPException(401, "bad signature")
    if abs(time.time() - int(x_timestamp)) > TOLERANCE:
        log.info("REJECTED too old"); raise HTTPException(401, "too old")
    c = db()
    if c.execute("INSERT OR IGNORE INTO seen VALUES (?, ?)", (x_signature, time.time())).rowcount == 0:
        log.info("REJECTED replay"); raise HTTPException(401, "already delivered")
    t = json.loads(body)["ticket"]
    queued = enqueue(c, t, "webhook")
    log.info(f"HD-{t['id']} [{t['priority']}] {'queued' if queued else 'not for chat'}")
    return {"queued": queued}

# ---- worker ----
def message(t):
    return {"author": "helpdesk-bot", "text": f"[{t['priority'].upper()}] HD-{t['id']}: {t['title']}\n"
            f"Requester: {t['requester']}\nTicket: http://localhost:8200/tickets/{t['id']}"}

def work(until_empty=True):
    c, hd, chat = db(), HelpDesk(), Chat()
    while True:
        row = c.execute("SELECT ticket, body, tries, chat_url FROM jobs WHERE state = 'ready' AND next_try <= ? ORDER BY next_try LIMIT 1", (time.time(),)).fetchone()
        if not row:
            if until_empty and not c.execute("SELECT 1 FROM jobs WHERE state = 'ready'").fetchone(): break
            time.sleep(0.5); continue
        tid, body, tries, url = row; t = json.loads(body)
        try:
            if not url:   # step 1: post (idempotency key: a retry after a timeout can't post twice)
                url = chat.post("helpdesk-urgent", message(t), idempotency_key=f"ticket-{tid}-created")["url"]
                c.execute("UPDATE jobs SET chat_url = ? WHERE ticket = ?", (url, tid))
            hd.request("PATCH", f"/tickets/{tid}", json={"chat_url": url})      # step 2: link back (safe to repeat)
            c.execute("UPDATE jobs SET state = 'done', tries = ? WHERE ticket = ?", (tries + 1, tid))
            log.info(f"HD-{tid} posted and linked: {url}")
        except (requests.HTTPError, requests.Timeout, requests.ConnectionError) as e:
            code = getattr(getattr(e, "response", None), "status_code", None)
            if (code and code < 500 and code != 429) or tries + 1 >= MAX_TRIES:
                c.execute("UPDATE jobs SET state = 'dead', tries = ?, last_error = ? WHERE ticket = ?", (tries + 1, str(e)[:200], tid))
                log.info(f"HD-{tid} DEAD LETTER: {e}")
            else:
                wait = min(60, 2 ** tries)
                c.execute("UPDATE jobs SET tries = ?, next_try = ?, last_error = ? WHERE ticket = ?", (tries + 1, time.time() + wait, str(e)[:200], tid))
                log.info(f"HD-{tid} {code or type(e).__name__}: retry in {wait} s")

# ---- reconcile ----
def reconcile():
    c, hd = db(), HelpDesk("report-bot", "tickets:read")
    row = c.execute("SELECT v FROM state WHERE k = 'reconcile_cursor'").fetchone()
    cursor = int(row[0]) if row else int(sys.argv[2]) if len(sys.argv) > 2 else 0
    found = 0
    while cursor is not None:
        page = hd.request("GET", "/tickets", params={"limit": 100, "cursor": cursor})
        for t in page["items"]:
            found += enqueue(c, t, "reconcile")
            last = t["id"]
        cursor = page["next_cursor"]
        if page["items"]: c.execute("INSERT OR REPLACE INTO state VALUES ('reconcile_cursor', ?)", (str(last),))
    log.info(f"reconcile: {found} missed ticket(s) queued")

if __name__ == "__main__":
    {"worker": work, "reconcile": reconcile}[sys.argv[1]]()
