"""Show the audit trail: python audit.py [request id]"""
import sqlite3, sys
db = sqlite3.connect("audit.db")
q, a = ("SELECT at, request_id, action, actor, detail FROM audit WHERE request_id = ? ORDER BY seq", (sys.argv[1],)) if len(sys.argv) > 1 else ("SELECT at, request_id, action, actor, detail FROM audit ORDER BY seq", ())
for r in db.execute(q, a): print(f"{r[0][11:19]}  {r[1]:<7} {r[2]:<14} {r[3]:<16} {r[4]}")
