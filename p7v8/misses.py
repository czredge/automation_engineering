"""Every miss in one run. python misses.py <label>"""
import json, sys
for r in map(json.loads, open(f"results/{sys.argv[1]}.jsonl")):
    for k in ("category", "priority", "draft"):
        if not r[k + "_ok"]: print(f"{r['id']} {k:9} expected {r[k][0]}, got {r[k][1]}   {r['text'][:64]}")
