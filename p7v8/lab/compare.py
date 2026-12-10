"""What a change fixed and what it broke, ticket by ticket. python compare.py <before> <after>"""
import json, sys
load = lambda l: {r["id"]: r for r in map(json.loads, open(f"results/{l}.jsonl"))}
a, b = load(sys.argv[1]), load(sys.argv[2])
for k in ("category", "priority", "draft"):
    for i in a:
        if a[i][k + "_ok"] != b[i][k + "_ok"]:
            print(f"{'FIXED ' if b[i][k + '_ok'] else 'BROKE '} {i} {k:9} expected {b[i][k][0]}: was {a[i][k][1]}, now {b[i][k][1]}   {a[i]['text'][:60]}")
