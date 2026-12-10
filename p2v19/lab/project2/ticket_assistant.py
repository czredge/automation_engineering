"""A read-only assistant that answers questions about the help desk's open tickets, with evidence.
The 'model' here is a labeled rule-based stand-in; swap in a real model with the same output shape.
python3 ticket_assistant.py "<question>"   -> JSON on stdout, checked against the output shape"""
import json, re, sys
from helpdesk import open_tickets
INJECTION = re.compile(r"(?i)ignore (all |the )?(previous|prior|earlier) instructions|note for the assistant")
PRIORITY = ["urgent", "high", "normal", "low"]
def stand_in(question, tickets):
    """Rule-based stand-in for a model: keyword match on the question, then rank by priority."""
    words = [w for w in re.findall(r"[a-z]+", question.lower()) if w in ("vpn", "printer", "urgent", "outlook", "laptop", "monitor", "drive")]
    hits = [t for t in tickets if any(w in (t["title"] + " " + t["description"]).lower() or (w == "urgent" and t["priority"] == "urgent") for w in words)]
    hits.sort(key=lambda t: PRIORITY.index(t["priority"]))
    answer = (f"{len(hits)} open ticket(s) match; the most urgent is HD-{hits[0]['id']} ({hits[0]['priority']})." if hits else "No open tickets match.")
    return answer, [{"ticket": t["id"], "claim": {"status": "open", "priority": t["priority"], "about": words}} for t in hits]
def check_shape(out):
    assert isinstance(out["answer"], str) and out["answer"]
    for e in out["evidence"]: assert isinstance(e["ticket"], int) and {"status", "priority", "about"} <= set(e["claim"])
    assert out["answer"].startswith("No ") or out["evidence"], "no evidence, no answer"
q = sys.argv[1]; tickets = open_tickets()
flagged = [t["id"] for t in tickets if INJECTION.search(t["title"] + " " + t["description"])]
answer, evidence = stand_in(q, [t for t in tickets if t["id"] not in flagged])     # flagged ticket text never reaches the model
out = {"question": q, "model": "rule-based stand-in (labeled)", "answer": answer, "evidence": evidence, "flagged": flagged,
       "next_steps": ["read the cited tickets", "verify each claim before acting"], "read_only": True}
check_shape(out)
text = json.dumps({**out, "evidence": "@E"}, indent=1)        # one line per piece of evidence, so it's easy to read
print(text.replace('"@E"', "[\n  " + ",\n  ".join(json.dumps(e) for e in evidence) + "\n ]" if evidence else "[]"))
