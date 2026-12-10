"""The three success measures, defined as code so nobody can argue about what they mean.
python measures.py <export.csv> [label]"""
import csv, statistics, sys
from datetime import date
rows = list(csv.DictReader(open(sys.argv[1]))); label = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]
d = date.fromisoformat
def workdays(a, b):
    n, step = 0, 1 if b >= a else -1
    while a != b:
        a = a.fromordinal(a.toordinal() + step)
        if a.weekday() < 5: n += step
    return n
notice = statistics.median(workdays(d(r["it_form_received"]), d(r["start_date"])) for r in rows)
day_one = sum(d(r["laptop_ready"]) <= d(r["start_date"]) for r in rows) / len(rows)
tickets = statistics.mean(int(r["access_tickets_first_week"]) for r in rows)
print(f"{label}: {len(rows)} starters")
print(f"  1. laptop ready on day one        {day_one:.0%}")
print(f"  2. IT notice before the start     median {notice:g} working days")
print(f"  3. access tickets in first week   {tickets:.1f} per starter")
