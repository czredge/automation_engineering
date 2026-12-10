"""Verify an answer before anyone acts on it: re-read every cited ticket and check each claim. python3 verify.py answer.json"""
import json, sys
from helpdesk import ticket
out = json.load(open(sys.argv[1])); results = []
for e in out["evidence"]:
    t = ticket(e["ticket"]); c = e["claim"]; text = (t["title"] + " " + t["description"]).lower()
    problems = [f"status is {t['status']}" for _ in [0] if t["status"] != c["status"]] + [f"priority is {t['priority']}, not {c['priority']}" for _ in [0] if t["priority"] != c["priority"]]
    topic_ok = any(w in text for w in c["about"] if w != "urgent") or ("urgent" in c["about"] and t["priority"] == "urgent")
    if not topic_ok: problems.append(f"it isn't about {', '.join(c['about'])}: \"{t['title']}\"")
    results.append(not problems); print(f"{'confirmed' if not problems else 'WRONG    '}  HD-{t['id']}  {t['title'][:40]:<40} " + ("; ".join(problems)))
print(f"{sum(results)} of {len(results)} claims confirmed" + (f"; flagged, not used: {', '.join('HD-' + str(f) for f in out['flagged'])}" if out["flagged"] else ""))
