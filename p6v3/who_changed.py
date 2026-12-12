"""Who changed this account, for whom, and why?  python who_changed.py <username>   - one query over the directory's audit log."""
import sqlite3, sys
c = sqlite3.connect("file:/srv/auto-lab/data/directory.db?mode=ro", uri=True)
rows = c.execute("""SELECT substr(at, 1, 16), caller, action, substr(target, instr(target, ':') + 1), coalesce(on_behalf_of, '-'), coalesce(request_id, '-'), coalesce(change, '')
                    FROM log WHERE (target = ? OR target LIKE ? || ':%') AND action NOT IN ('get_user', 'list_users') AND result < 400
                    ORDER BY at""", (sys.argv[1], sys.argv[1])).fetchall()
print(f"{'when':<17} {'by':<16} {'did':<14} {'what':<10} {'for':<18} {'request':<22} change")
for r in rows[-int(sys.argv[2]) if len(sys.argv) > 2 else 0:]: print(f"{r[0]:<17} {r[1]:<16} {r[2]:<14} {r[3] if r[3] != sys.argv[1] else '':<10} {r[4][:18]:<18} {(r[5][:19] + '...') if len(r[5]) > 22 else r[5]:<22} {r[6]}")
