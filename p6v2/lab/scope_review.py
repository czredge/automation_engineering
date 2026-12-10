"""Help desk clients: allowed scopes vs what was used, from the auth log. python scope_review.py <since>"""
import json, sys, collections
since = sys.argv[1]
clients = json.load(open("/srv/auto-lab/secrets/ticketing-clients.json"))
used, refused, tokens = collections.defaultdict(set), collections.defaultdict(set), collections.Counter()
for line in open("/srv/auto-lab/data/ticketing-auth.log"):
    e = json.loads(line)
    if e["at"] < since: continue
    if e["event"] == "use": used[e["client"]].add(e["scope"])
    elif e["event"] == "token": tokens[e["client"]] += 1
    elif e["event"] == "refused": refused[e["client"]].add(f"{e['scope']} ({e['why']})")
for name, c in clients.items():
    unused = [s for s in c["scopes"] if s not in used[name]]
    print(f"{name:<20} allowed: {' '.join(c['scopes']):<42} tokens: {tokens[name]:>2}" + (f"   unused: {' '.join(unused)}" if unused else "") + (f"   refused: {'; '.join(sorted(refused[name]))}" if refused[name] else ""))
gone = sorted(set(used) - set(clients))
if gone: print(f"used but no longer exists: {', '.join(gone)}")
