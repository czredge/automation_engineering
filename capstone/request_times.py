"""Where does the time go in an access request? python request_times.py <access_requests.csv>"""
import csv, statistics, sys
from datetime import date
rows = list(csv.DictReader(open(sys.argv[1]))); d = date.fromisoformat
def wd(a, b):
    n = 0
    while a < b:
        a = a.fromordinal(a.toordinal() + 1); n += a.weekday() < 5
    return n
med = lambda xs: statistics.median(xs)
print(f"{len(rows)} access requests last quarter")
print(f"request to access (median):          {med([wd(d(r['raised']), d(r['done'])) for r in rows]):g} working days")
print(f"  until the approver was asked:      {med([wd(d(r['raised']), d(r['approval_asked'])) for r in rows]):g}  ({sum(r['needed_clarification'] == 'yes' for r in rows)} needed IT to ask 'which group?')")
print(f"  waiting for the approver (email):  {med([wd(d(r['approval_asked']), d(r['approved'])) for r in rows]):g}")
print(f"  approved to done:                  {med([wd(d(r['approved']), d(r['done'])) for r in rows]):g}")
print(f"requests for the it group: {sum(r['group'] == 'it' for r in rows)}")
