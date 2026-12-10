"""The three success measures from the scope. python measures.py <invoices.csv> <label>"""
import csv, statistics, sys
from datetime import date
rows = list(csv.DictReader(open(sys.argv[1]))); d = date.fromisoformat
def wd(a, b):
    n = 0
    while a < b:
        a = a.fromordinal(a.toordinal() + 1); n += a.weekday() < 5
    return n
no_po = [r for r in rows if r["po_on_invoice"] == "no"]; late = [r for r in rows if d(r["paid"]) > d(r["due"])]
print(f"{sys.argv[2]}: {len(rows)} invoices, {len(no_po)} without a PO")
print(f"  1. days until the supplier is asked (median)     {statistics.median(wd(d(r['received']), d(r['chased'])) for r in no_po):g}")
print(f"  2. days to approval without a PO (median)        {statistics.median(wd(d(r['received']), d(r['approved'])) for r in no_po):g}")
print(f"  3. paid late                                     {len(late)} of {len(rows)} ({len(late) / len(rows):.0%})")
slow = [r for r in no_po if wd(d(r['received']), d(r['po_received'])) > 2]
if slow: print(f"  suppliers slower than 2 working days to send the PO: " + ", ".join(sorted({r['supplier'] for r in slow})))
