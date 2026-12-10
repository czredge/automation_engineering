"""Score each task: hours saved per month, payback, and a decision."""
import csv, collections, yaml

rows = list(csv.DictReader(open("tickets.csv")))
months = len({r["opened"][:7] for r in rows})
hours = collections.Counter()
for r in rows:
    hours[r["category"]] += int(r["minutes"]) / 60 / months
judg = yaml.safe_load(open("tasks.yaml"))

out = []
for task, j in judg.items():
    saved = hours[task] * j["saved_share"]
    net = saved - j["upkeep_hours"]
    payback = j["build_hours"] / net if net > 0 else float("inf")
    if j.get("already_exists"):
        decision = "use what exists"
    elif j["saved_share"] < 0.3:
        decision = "leave manual; automate one step at most"
    elif payback <= 3 or j["risk"] == "high":
        decision = "automate"
    else:
        decision = "later"
    out.append((task, hours[task], saved, net, payback, j["risk"], decision))

print(f"{'task':<26}{'hours/mo':>9}{'saved/mo':>9}{'net/mo':>8}{'payback':>9}  {'risk':<7} decision")
for t, h, s, n, p, risk, d in sorted(out, key=lambda o: o[4]):
    pb = f"{p:.1f} mo" if p != float("inf") else "never"
    print(f"{t:<26}{h:>9.1f}{s:>9.1f}{n:>8.1f}{pb:>9}  {risk:<7} {d}")
