"""Write the evaluation report: one row per run, then what changed. python report.py <run> <run> ..."""
import json, sys, subprocess
runs = sys.argv[1:]
out = ["# Ticket workflow evaluation", "", "Test set: testset.jsonl (30 labelled tickets).", "",
       "| run | category | priority | draft cites right article |", "|---|---|---|---|"]
for l in runs:
    rows = [json.loads(x) for x in open(f"results/{l}.jsonl")]
    out.append(f"| {l} | " + " | ".join(f"{sum(r[k + '_ok'] for r in rows)}/{len(rows)}" for k in ("category", "priority", "draft")) + " |")
for a, b in zip(runs, runs[1:]):
    diff = subprocess.run([sys.executable, "compare.py", a, b], capture_output=True, text=True).stdout.strip()
    out += ["", f"## {a} -> {b}", "", "```", diff or "no changes", "```"]
open("eval_report.md", "w").write("\n".join(out) + "\n"); print("\n".join(out[4:6 + len(runs)]))
