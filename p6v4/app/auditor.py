"""Auditor: writes every audit event to an append-only table (audit.db). Nothing else writes there."""
import json, os, sqlite3
from access_mq import connect, run
db = sqlite3.connect(os.environ.get("AUDIT_DB", "audit.db"), isolation_level=None)
db.execute("CREATE TABLE IF NOT EXISTS audit (seq INTEGER PRIMARY KEY, at TEXT, request_id TEXT, action TEXT, actor TEXT, detail TEXT)")
db.execute("CREATE TRIGGER IF NOT EXISTS no_update BEFORE UPDATE ON audit BEGIN SELECT RAISE(ABORT, 'audit is append-only'); END")
db.execute("CREATE TRIGGER IF NOT EXISTS no_delete BEFORE DELETE ON audit BEGIN SELECT RAISE(ABORT, 'audit is append-only'); END")
def handle(ch, method, props, body):
    a = json.loads(body)
    db.execute("INSERT INTO audit (at, request_id, action, actor, detail) VALUES (?,?,?,?,?)", (a["at"], a["request_id"], a["action"], a["actor"], a["detail"]))
    ch.basic_ack(method.delivery_tag)
conn, ch = connect(); ch.basic_consume("access.audit", handle); run(conn, os.environ.get("HEARTBEAT_FILE", "/tmp/auditor.alive"))
