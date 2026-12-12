"""The capstone's measures: last quarter vs the 4-week pilot, plus 'changes without approval' from the real logs.
python value.py"""
import csv, json, sqlite3, statistics
from datetime import date
d = date.fromisoformat
def wd(a, b):
    n = 0
    while a < b:
        a = a.fromordinal(a.toordinal() + 1); n += a.weekday() < 5
    return n
def m(rows):
    return (statistics.median(wd(d(r["raised"]), d(r["done"])) for r in rows), sum(r["needed_clarification"] == "yes" for r in rows), len(rows),
            statistics.median(wd(d(r["approval_asked"]), d(r["approved"])) for r in rows))
before, pilot = list(csv.DictReader(open("access_requests.csv"))), list(csv.DictReader(open("access_pilot.csv")))
for name, rows in (("last quarter", before), ("pilot, 4 weeks", pilot)):
    days, clar, n, wait = m(rows)
    print(f"{name:<15} {n} requests   request to access (median) {days:g} days   'which group?' {clar} ({clar / n:.0%})   waiting for the approver {wait:g}")
mine = [r for r in pilot if r["route"] == "assistant"]
print(f"handled by the assistant: {len(mine)} of {len(pilot)}; median request to access {m(mine)[0]:g} days; slowest {max(wd(d(r['raised']), d(r['done'])) for r in mine)} days")
# measure 3 from the real logs: every directory change by svc-access must match an approved change set
adds = sqlite3.connect("/srv/auto-lab/data/directory.db").execute("SELECT request_id FROM log WHERE caller='svc-access' AND action='add_member' AND result=204").fetchall()
sets = dict(sqlite3.connect("/srv/auto-lab/work/hitl/approvals.db").execute("SELECT id, status FROM sets").fetchall())
unapproved = [rid for (rid,) in adds if sets.get((rid or " ").split()[-1]) != "approved"]
print(f"directory changes by the assistant's approval service: {len(adds)}; without an approved change set: {len(unapproved)}")
