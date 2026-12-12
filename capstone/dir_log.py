"""The directory's own audit log for a user (lab admin view). python dir_log.py <username> [n]"""
import sqlite3, sys
c = sqlite3.connect("/srv/auto-lab/data/directory.db")
for at, caller, action, target, result, obo, rid, reason, change in c.execute(
        "SELECT * FROM log WHERE target LIKE ? AND action != 'get_user' ORDER BY rowid DESC LIMIT ?", (sys.argv[1] + "%", int(sys.argv[2]) if len(sys.argv) > 2 else 3)):
    print(f"{at[:19]}  {caller:<11} {action:<11} {target:<24} {result}  on behalf of {obo}  request {rid}  reason: {reason}")
