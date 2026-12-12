"""Check the delivery against how it's judged. python check_delivery.py
  1. solves the stated problem   2. measures met or honestly explained   3. another engineer could take it over"""
import os, re, subprocess, sys
res = []
def check(name, ok, detail): res.append(ok); print(f"{'PASS' if ok else 'FAIL'}  {name:<36} {detail}")
need = ["notes.md", "scope.md", "po_check.py", "handover/README.md", "handover/runbook.md", "handover/support.md", "handover/handover_test.md", "user_guide.md", "value_report.md"]
missing = [f for f in need if not os.path.exists(f)]
check("every deliverable is there", not missing, f"{len(need) - len(missing)} of {len(need)}" + (f", missing {missing}" if missing else ""))
out = subprocess.run([sys.executable, "measures.py", "pilot_invoices.csv", "pilot"], capture_output=True, text=True).stdout
asked = float(re.search(r"asked \(median\)\s+([\d.]+)", out).group(1))
check("solves the stated problem", asked == 0, f"suppliers asked after a median of {asked:g} days (was 4)")
report = open("value_report.md").read()
rows = re.findall(r"^\| \d\. .*\| (met|missed) \|$", report, re.M)
explained = all(s == "met" for s in rows) or "**Caveats**" in report
check("measures met or honestly explained", len(rows) == 3 and explained and "**Caveats**" in report, f"{rows.count('met')} met, {rows.count('missed')} missed, caveats {'written' if '**Caveats**' in report else 'missing'}")
test = open("handover/handover_test.md").read(); runbook = open("handover/runbook.md").read()
check("another engineer could take it over", "Accepted by:" in test and "dry-run" in runbook, "handover test accepted by " + test.split("Accepted by:")[1].strip())
print(f"{sum(res)} of {len(res)} checks passed")
