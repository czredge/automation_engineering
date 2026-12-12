"""Where does the help desk's time go? Tickets, minutes and resolution paths per category."""
import csv, statistics, collections, sys

rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else "tickets.csv")))
months = len({r["opened"][:7] for r in rows})
by = collections.defaultdict(list)
for r in rows:
    by[r["category"]].append(r)

out = []
for cat, rs in by.items():
    mins = sorted(int(r["minutes"]) for r in rs)
    p90 = mins[int(len(mins) * 0.9) - 1]
    out.append((cat, len(rs) / months, statistics.median(mins), p90, sum(mins) / 60 / months, len({r["resolution"] for r in rs})))
out.sort(key=lambda o: -o[4])
print(f"{months} months, {len(rows)} tickets\n")
print(f"{'category':<26}{'per month':>10}{'median min':>12}{'p90 min':>9}{'hours/month':>13}{'paths':>7}")
for cat, pm, med, p90, h, paths in out:
    print(f"{cat:<26}{pm:>10.0f}{med:>12.0f}{p90:>9}{h:>13.1f}{paths:>7}")
