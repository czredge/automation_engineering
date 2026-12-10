"""First draft of the value numbers. python value_v1.py"""
import csv, statistics
from datetime import date
d = date.fromisoformat
before = list(csv.DictReader(open("starters.csv")))
pilot = [r for r in csv.DictReader(open("pilot_period.csv")) if r["department"] == "Warehouse"]
day_one = lambda rows: sum(d(r["laptop_ready"]) <= d(r["start_date"]) for r in rows) / len(rows)
tickets = lambda rows: statistics.mean(int(r["access_tickets_first_week"]) for r in rows)
print(f"laptop ready on day one: {day_one(before):.0%} -> {day_one(pilot):.0%}")
saved = (tickets(before) - tickets(pilot)) * 160 * 0.5 * 12      # tickets avoided x 160 starters a year x half an hour x ... a year
print(f"hours saved a year: {saved:,.0f}")
