"""Audit query: how did <user> get <group>? One query across the directory's log and the access audit trail, joined on the request id.
python who_granted.py <username> <group>"""
import sqlite3, sys
c = sqlite3.connect("file:/srv/auto-lab/data/directory.db?mode=ro", uri=True)
c.execute("ATTACH 'file:/srv/auto-lab/data/access-audit/audit.db?mode=ro' AS a")
q = """SELECT d.at, d.caller, d.request_id, d.on_behalf_of,
              (SELECT detail FROM a.audit WHERE request_id = d.request_id AND action = 'requested'),
              (SELECT at || ' by ' || actor FROM a.audit WHERE request_id = d.request_id AND action = 'approved'),
              (SELECT at FROM a.audit WHERE request_id = d.request_id AND action = 'notified')
       FROM log d WHERE d.action = 'add_member' AND d.target = ? || ':' || ? AND d.result < 400 ORDER BY d.at"""
for at, caller, rid, for_, asked, approved, notified in c.execute(q, sys.argv[1:3]):
    print(f"{sys.argv[1]} added to {sys.argv[2]} at {at[:19]} by {caller}, request {rid or '(none recorded)'}")
    print(f"  asked:    {asked or '-'}\n  approved: {approved or '-'}\n  told:     {notified or '-'}")
