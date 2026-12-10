"""Check an export: how many rows, any repeats, any gaps in the ids."""
import json, sys
ids = [json.loads(l)["id"] for l in open(sys.argv[1])]
u = set(ids)
gaps = [i for i in range(min(u), max(u) + 1) if i not in u] if u else []
print(f"rows {len(ids)}, unique ids {len(u)}, repeated {len(ids) - len(u)}, ids {min(u)}..{max(u)}, missing in between {len(gaps)}")
