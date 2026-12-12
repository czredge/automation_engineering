"""Who changed what in the directory? python who.py [username]  - reads the directory's own log."""
import sqlite3, sys
c = sqlite3.connect("file:/srv/auto-lab/data/directory.db?mode=ro", uri=True)
q = "SELECT caller, action, count(*), max(at) FROM log WHERE action NOT IN ('get_user','list_users','list_groups')"
a = ()
if len(sys.argv) > 1: q += " AND target LIKE ?"; a = (sys.argv[1] + "%",)
for r in c.execute(q + " GROUP BY caller, action ORDER BY caller, action", a): print(f"{r[0]:<18} {r[1]:<16} {r[2]:>4}   last {r[3][:16]}")
