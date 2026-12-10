"""Value of the pilot, like for like: Warehouse before vs Warehouse during the pilot, with the other teams in the same weeks
as a comparison. Plus the run log and adoption. python value.py"""
import csv, json, statistics
from datetime import date
d = date.fromisoformat
def wd(a, b):
    n, step = 0, 1 if b >= a else -1
    while a != b:
        a = a.fromordinal(a.toordinal() + step)
        if a.weekday() < 5: n += step
    return n
def measures(rows):
    late = [wd(d(r["start_date"]), d(r["laptop_ready"])) for r in rows if d(r["laptop_ready"]) > d(r["start_date"])]
    return {"n": len(rows), "day_one": 1 - len(late) / len(rows), "lost_days": sum(late) / len(rows),
            "notice": statistics.median(wd(d(r["it_form_received"]), d(r["start_date"])) for r in rows),
            "tickets": statistics.mean(int(r["access_tickets_first_week"]) for r in rows),
            "in_stock": sum(r["laptop_in_stock"] == "yes" for r in rows) / len(rows)}
before = list(csv.DictReader(open("starters.csv"))); during = list(csv.DictReader(open("pilot_period.csv")))
groups = {"Warehouse, last quarter": [r for r in before if r["department"] == "Warehouse"],
          "Warehouse, pilot (4 weeks)": [r for r in during if r["department"] == "Warehouse"],
          "other teams, same 4 weeks": [r for r in during if r["department"] != "Warehouse"]}
print(f"{'':<28}{'starters':>9}{'laptop day one':>16}{'days lost/starter':>19}{'notice (median)':>17}{'access tickets':>16}{'laptop in stock':>17}")
m = {}
for name, rows in groups.items():
    m[name] = x = measures(rows)
    print(f"{name:<28}{x['n']:>9}{x['day_one']:>16.0%}{x['lost_days']:>19.1f}{x['notice']:>17g}{x['tickets']:>16.1f}{x['in_stock']:>17.0%}")
b, p = m["Warehouse, last quarter"], m["Warehouse, pilot (4 weeks)"]
log = [json.loads(l) for l in open("pilot_run.log")]
runs = [e for e in log if e["action"] == "run"]; rejected = [e for e in log if e["action"] == "rejected"]
adopt = list(csv.DictReader(open("pilot_adoption.csv"))); answered = [a for a in adopt if a["answered"] == "yes"]
print()
print(f"starter days without a laptop avoided: {(b['lost_days'] - p['lost_days']) * p['n']:.0f} over {p['n']} starters")
for mins in (10, 15, 20):
    print(f"IT time saved on access tickets at {mins} min each: {(b['tickets'] - p['tickets']) * p['n'] * mins / 60:.1f} hours in 4 weeks")
print(f"bad HR rows caught before they became wrong tickets: {len(rejected)}")
print(f"managers answered: {len(answered)} of {len(adopt)}, median {statistics.median(int(a['working_days_to_answer']) for a in answered):g} working day(s)")
print(f"nightly runs: {len(runs)} of 28 (one missed night, alerted and run by hand)")
