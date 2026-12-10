"""Monitor for the lab's automations: collects queue depth, consumers, n8n runs and job heartbeats every 30 seconds,
keeps the history, alerts on failures AND on silence, and serves a small dashboard.
  GET  /                 dashboard
  POST /heartbeat/{job}  a job says "I ran" (optionally ?status=ok|failed)"""
import json, os, smtplib, sqlite3, threading, time, datetime as dt
from email.message import EmailMessage
import requests, yaml
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
E = lambda k, d=None: os.environ.get(k, d)
RULES = yaml.safe_load(open(E("RULES", "rules.yaml")))
DB = E("MONITOR_DB", "monitor.db")
MQ = (E("RABBITMQ_API", "http://localhost:15672/api"), ("monitor", open(E("RABBITMQ_PASSWORD_FILE")).read().strip()))
N8N = (E("N8N_API", "http://localhost:5678/api/v1"), open(E("N8N_API_KEY_FILE")).read().strip())
CHAT = (E("CHAT_URL", "http://localhost:8300"), open(E("CHAT_TOKEN_FILE")).read().strip())
app = FastAPI(title="automation monitor")
now = lambda: dt.datetime.now(dt.timezone.utc)

def db():
    c = sqlite3.connect(DB, isolation_level=None)
    c.execute("CREATE TABLE IF NOT EXISTS sample (at TEXT, metric TEXT, value REAL)")
    c.execute("CREATE TABLE IF NOT EXISTS heartbeat (job TEXT PRIMARY KEY, at TEXT, status TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS alert (key TEXT PRIMARY KEY, state TEXT, since TEXT, text TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS runs (workflow TEXT, id TEXT PRIMARY KEY, status TEXT, started TEXT, seconds REAL)")
    return c

def collect(c):
    t = now().isoformat(timespec="seconds"); problems = {}
    queues = {q["name"]: q for q in requests.get(f"{MQ[0]}/queues/%2F", auth=MQ[1], timeout=10).json()}
    for name, rule in RULES["queues"].items():
        q = queues.get(name, {}); n, cons = q.get("messages", 0), q.get("consumers", 0)
        c.execute("INSERT INTO sample VALUES (?,?,?)", (t, f"queue:{name}", n)); c.execute("INSERT INTO sample VALUES (?,?,?)", (t, f"consumers:{name}", cons))
        if cons == 0: problems[f"queue:{name}"] = f"{rule['owner']}: nobody is consuming {name}" + (f" and {n} message(s) are waiting" if n else " (it's empty, for now)")
    for name in RULES["dead_letter_queues"]:
        n = queues.get(name, {}).get("messages", 0)
        prev = c.execute("SELECT value FROM sample WHERE metric=? ORDER BY at DESC LIMIT 1", (f"queue:{name}",)).fetchone()
        c.execute("INSERT INTO sample VALUES (?,?,?)", (t, f"queue:{name}", n))
        if prev and n > prev[0]: problems[f"dead:{name}:{t[:16]}"] = f"{int(n - prev[0])} new message(s) in {name} (now {n})"
    wfs = {w["id"]: w["name"] for w in requests.get(f"{N8N[0]}/workflows", headers={"X-N8N-API-KEY": N8N[1]}, timeout=10).json()["data"]}
    for e in requests.get(f"{N8N[0]}/executions", params={"limit": 100}, headers={"X-N8N-API-KEY": N8N[1]}, timeout=10).json()["data"]:
        if not e.get("stoppedAt"): continue
        secs = (dt.datetime.fromisoformat(e["stoppedAt"].replace("Z", "+00:00")) - dt.datetime.fromisoformat(e["startedAt"].replace("Z", "+00:00"))).total_seconds()
        c.execute("INSERT OR IGNORE INTO runs VALUES (?,?,?,?,?)", (wfs.get(e["workflowId"], e["workflowId"]), e["id"], e["status"], e["startedAt"], secs))
    since = (now() - dt.timedelta(minutes=15)).isoformat()
    for wf in RULES["workflows"]:
        bad = c.execute("SELECT count(*) FROM runs WHERE workflow=? AND status='error' AND started >= ?", (wf, since)).fetchone()[0]
        if bad: problems[f"n8n:{wf}"] = f"n8n workflow '{wf}': {bad} failed run(s) in the last 15 minutes"
    for job, rule in RULES["heartbeats"].items():
        hb = c.execute("SELECT at, status FROM heartbeat WHERE job=?", (job,)).fetchone()
        limit = dt.timedelta(hours=rule["every_hours"] + rule["grace_hours"])
        if not hb: problems[f"hb:{job}"] = f"{job} has never reported in"
        elif now() - dt.datetime.fromisoformat(hb[0]) > limit: problems[f"hb:{job}"] = f"{job} hasn't run since {hb[0][:16]} (expected every {rule['every_hours']}h)"
        elif hb[1] != "ok": problems[f"hb:{job}"] = f"{job}'s last run reported '{hb[1]}' at {hb[0][:16]}"
    return problems

def notify(subject, text):
    m = EmailMessage(); m["From"] = "monitor@larkfield.example"; m["To"] = RULES["alert_to"]["email"]; m["Subject"] = subject; m.set_content(text)
    with smtplib.SMTP(E("SMTP_HOST", "localhost"), int(E("SMTP_PORT", "1025"))) as s: s.send_message(m)
    requests.post(f"{CHAT[0]}/api/channels/{RULES['alert_to']['chat']}/messages", json={"author": "monitor", "text": f"{subject}\n{text}"},
                  headers={"Authorization": f"Bearer {CHAT[1]}"}, timeout=10)

def evaluate(c, problems):
    """Alert once when a problem starts, once when it ends: no repeats every 30 seconds."""
    firing = {k: v for k, v in c.execute("SELECT key, text FROM alert WHERE state='firing'")}
    for k, text in problems.items():
        if k in firing and firing[k] != text:          # same problem, new details (e.g. "never reported" -> "last run failed")
            c.execute("UPDATE alert SET text=? WHERE key=?", (text, k)); notify(f"[FIRING] {text}", text)
        if k not in firing:
            c.execute("INSERT OR REPLACE INTO alert VALUES (?, 'firing', ?, ?)", (k, now().isoformat(timespec="seconds"), text)); notify(f"[FIRING] {text}", text)
    for k, text in firing.items():
        if k not in problems and not k.startswith("dead:"):
            c.execute("UPDATE alert SET state='resolved', since=? WHERE key=?", (now().isoformat(timespec="seconds"), k)); notify(f"[RESOLVED] {text}", "back to normal")
        elif k.startswith("dead:") and k not in problems:
            c.execute("UPDATE alert SET state='resolved' WHERE key=?", (k,))
    open(E("HEARTBEAT_FILE", "/tmp/alive"), "w").close()     # the monitor's own health

def loop():
    while True:
        try:
            c = db(); evaluate(c, collect(c)); c.close()
        except Exception as e: print("collect failed:", repr(e), flush=True)
        time.sleep(30)

@app.on_event("startup")
def start(): threading.Thread(target=loop, daemon=True).start()

@app.post("/heartbeat/{job}")
def heartbeat(job: str, status: str = "ok"):
    c = db(); c.execute("INSERT OR REPLACE INTO heartbeat VALUES (?,?,?)", (job, now().isoformat(timespec="seconds"), status)); return {"job": job, "status": status}

def spark(values, w=220, h=36):
    if not values: return ""
    top = max(max(values), 1); step = w / max(len(values) - 1, 1)
    pts = " ".join(f"{i * step:.0f},{h - 3 - v / top * (h - 6):.0f}" for i, v in enumerate(values))
    return f'<svg width="{w}" height="{h}"><polyline points="{pts}" fill="none" stroke="currentColor" stroke-width="2"/></svg>'

@app.get("/", response_class=HTMLResponse)
def dashboard():
    c = db(); rows = []
    for name, rule in RULES["queues"].items():
        hist = [v for (v,) in c.execute("SELECT value FROM sample WHERE metric=? ORDER BY at DESC LIMIT 60", (f"queue:{name}",))][::-1]
        cons = c.execute("SELECT value FROM sample WHERE metric=? ORDER BY at DESC LIMIT 1", (f"consumers:{name}",)).fetchone()
        ok = cons and cons[0] > 0
        rows.append(f"<tr class={'ok' if ok else 'bad'}><td>{name}</td><td>{rule['owner']}</td><td>{int(hist[-1]) if hist else '-'}</td><td>{int(cons[0]) if cons else '-'}</td><td>{spark(hist)}</td></tr>")
    day = (now() - dt.timedelta(hours=24)).isoformat()
    wf = []
    for name in RULES["workflows"]:
        n, ok, avg = c.execute("SELECT count(*), sum(status='success'), avg(seconds) FROM runs WHERE workflow=? AND started>=?", (name, day)).fetchone()
        rate = f"{100 * (ok or 0) / n:.0f}%" if n else "-"
        wf.append(f"<tr class={'ok' if not n or ok == n else 'bad'}><td>{name}</td><td>{n}</td><td>{rate}</td><td>{f'{avg:.1f}s' if avg else '-'}</td></tr>")
    hb = [f"<tr><td>{j}</td><td>{(r[0][:16].replace('T', ' ') + ' UTC') if r else 'never'}</td><td>{r[1] if r else '-'}</td><td>every {RULES['heartbeats'][j]['every_hours']}h</td></tr>"
          for j in RULES["heartbeats"] for r in [c.execute("SELECT at, status FROM heartbeat WHERE job=?", (j,)).fetchone()]]
    al = [f"<tr class={'bad' if s == 'firing' else 'ok'}><td>{s.upper()}</td><td>{since[:16].replace('T', ' ')}</td><td>{t}</td></tr>"
          for s, since, t in c.execute("SELECT state, since, text FROM alert ORDER BY since DESC LIMIT 8")]
    T = lambda title, head, body: f"<h2>{title}</h2><table><tr>{''.join(f'<th>{h}</th>' for h in head)}</tr>{''.join(body) or '<tr><td>none</td></tr>'}</table>"
    return f"""<!doctype html><meta charset=utf-8><title>Automation monitor</title><meta http-equiv=refresh content=30>
<style>body{{font:15px system-ui;margin:28px;background:#f5f6f8;color:#1b2430}}h1{{font-size:22px}}h2{{font-size:15px;margin:22px 0 6px;color:#555}}
table{{border-collapse:collapse;background:#fff;min-width:760px}}td,th{{padding:6px 12px;border-bottom:1px solid #e3e6ea;text-align:left}}
tr.bad td:first-child{{border-left:5px solid #c0392b}}tr.ok td:first-child{{border-left:5px solid #1e8e5a}}tr.bad{{color:#a12a1e}}</style>
<h1>Automation monitor <small style="font-weight:400;color:#777">{now().strftime('%Y-%m-%d %H:%M')} UTC</small></h1>
{T("Alerts", ["state", "since (UTC)", "what"], al)}
{T("Queues: waiting work and who's taking it", ["queue", "owner", "waiting", "consumers", "last 30 min"], rows)}
{T("n8n workflows, last 24 hours", ["workflow", "runs", "success", "average time"], wf)}
{T("Heartbeats", ["job", "last run", "status", "expected"], hb)}"""
