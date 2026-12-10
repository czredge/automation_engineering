"""Check what Finance said against last quarter's invoices. python invoice_times.py <invoices.csv>"""
import csv, statistics, sys
from datetime import date
rows = list(csv.DictReader(open(sys.argv[1]))); d = date.fromisoformat
def wd(a, b):
    n = 0
    while a < b:
        a = a.fromordinal(a.toordinal() + 1); n += a.weekday() < 5
    return n
no_po = [r for r in rows if r["po_on_invoice"] == "no"]; po = [r for r in rows if r["po_on_invoice"] == "yes"]
late = [r for r in rows if d(r["paid"]) > d(r["due"])]
print(f"{len(rows)} invoices; {len(no_po)} arrived without a PO number ({len(no_po) / len(rows):.0%})")
print(f"days from arrival to approval (median): with PO {statistics.median(wd(d(r['received']), d(r['approved'])) for r in po):g}, without PO {statistics.median(wd(d(r['received']), d(r['approved'])) for r in no_po):g}")
print(f"days from arrival until the supplier was asked for the PO (median): {statistics.median(wd(d(r['received']), d(r['chased'])) for r in no_po):g}")
print(f"paid late: {len(late)} of {len(rows)}; {sum(r['po_on_invoice'] == 'no' for r in late)} of them had no PO number")
