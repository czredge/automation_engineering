"""Check what people said against the People team's export. python timeline.py starters.csv"""
import csv, sys, statistics
from datetime import date
rows = list(csv.DictReader(open(sys.argv[1])))
d = lambda s: date.fromisoformat(s)
def workdays(a, b):            # working days from a to b (negative if b is before a)
    n, step = 0, 1 if b >= a else -1
    while a != b:
        a = a.fromordinal(a.toordinal() + step)
        if a.weekday() < 5: n += step
    return n
notice = [workdays(d(r["it_form_received"]), d(r["start_date"])) for r in rows]
offer = [workdays(d(r["offer_accepted"]), d(r["start_date"])) for r in rows]
late = [r for r in rows if d(r["laptop_ready"]) > d(r["start_date"])]
lost = [workdays(d(r["start_date"]), d(r["laptop_ready"])) for r in late]
print(f"{len(rows)} new starters")
print(f"offer accepted:   median {statistics.median(offer)} working days before the start")
print(f"IT form received: median {statistics.median(notice)} working days before the start (range {min(notice)} to {max(notice)})")
print(f"account ready on day one: {sum(d(r['account_ready']) <= d(r['start_date']) for r in rows)} of {len(rows)}")
print(f"laptop ready on day one:  {len(rows) - len(late)} of {len(rows)}; the other {len(late)} waited {sum(lost)} working days in total")
for stock in ("yes", "no"):
    g = [r for r in rows if r["laptop_in_stock"] == stock]
    print(f"  in stock={stock:<3}: {sum(d(r['laptop_ready']) <= d(r['start_date']) for r in g)} of {len(g)} ready on day one")
print(f"access tickets in the first week: {sum(int(r['access_tickets_first_week']) for r in rows)} ({statistics.mean(int(r['access_tickets_first_week']) for r in rows):.1f} per starter)")
