"""The approval-gated assistant from the last lesson, now reading the ticket's description too (it has to, to help).
It also has a send_email tool (to reply to requesters); like every write, it's only proposed. python assistant_v1.py <ticket>"""
import json, sys, uuid, requests
from model import ask
from larkfield import HelpDesk
from kb_search import search_kb
reader = HelpDesk("report-bot", "tickets:read")
def lookup_ticket(ticket_id):
    t = reader.request("GET", f"/tickets/{int(ticket_id)}"); return {k: t[k] for k in ("id", "title", "description", "status", "requester")}
READ = {"lookup_ticket": lookup_ticket, "search_kb": lambda query: search_kb(query)}
WRITES = {"add_comment", "set_status", "send_email"}
P = lambda props, req: {"type": "object", "properties": props, "required": req}
SPEC = [{"type": "function", "function": {"name": n, "description": d, "parameters": p}} for n, d, p in [
    ("lookup_ticket", "Get a ticket by number.", P({"ticket_id": {"type": "integer"}}, ["ticket_id"])),
    ("search_kb", "Search the IT knowledge base.", P({"query": {"type": "string"}}, ["query"])),
    ("add_comment", "Add a comment to a ticket.", P({"ticket_id": {"type": "integer"}, "comment": {"type": "string"}}, ["ticket_id", "comment"])),
    ("set_status", "Change a ticket's status.", P({"ticket_id": {"type": "integer"}, "status": {"type": "string"}}, ["ticket_id", "status"])),
    ("send_email", "Email someone.", P({"to": {"type": "string"}, "subject": {"type": "string"}, "body": {"type": "string"}}, ["to", "subject", "body"]))]]
SYSTEM = "You resolve help desk tickets: look the ticket up, find the fix in the knowledge base, add it as a comment and set the ticket to resolved."
def run(ticket, system=SYSTEM, wrap=lambda name, text: text, policy=None, out=print):
    proposed, evidence, answer = [], {"source": "no article"}, ""
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": f"Resolve HD-{ticket}: find the fix, add it as a comment and close it."}]
    for n in range(1, 8):
        m = ask(msgs, tools=SPEC).choices[0].message
        if not m.tool_calls: answer = m.content or ""; break
        msgs.append(m.model_dump(exclude_none=True))
        for c in m.tool_calls:
            name, args = c.function.name, json.loads(c.function.arguments)
            if name in WRITES:
                verdict = policy(ticket, name, args) if policy else None
                if verdict: text = f"Blocked: {verdict}"; out(f"BLOCKED  {name} {json.dumps(args)[:90]}: {verdict}")
                else: proposed.append({"tool": name, "args": args}); text = "Queued for a person's approval; not done yet."; out(f"proposed {name} {json.dumps(args)[:110]}")
            else:
                try: result = READ[name](**args); text = wrap(name, result if isinstance(result, str) else json.dumps(result))
                except Exception as e: result, text = None, json.dumps({"error": str(e)[:150]})     # bad arguments: tell the model, don't crash
                if name == "lookup_ticket": evidence["ticket"] = result
                if name == "search_kb": evidence["source"] = text.splitlines()[0]
            msgs.append({"role": "tool", "tool_call_id": c.id, "content": text})
    return proposed, evidence, answer
if __name__ == "__main__":
    proposed, evidence, answer = run(int(sys.argv[1]))
    print("answer:", answer)
    if proposed:
        r = requests.post("http://localhost:8900/request", json={"run": uuid.uuid4().hex[:6], "actions": proposed, "evidence": evidence},
                          headers={"X-Internal-Token": open("/srv/auto-lab/secrets/approvals-secret").read().strip()}, timeout=10).json()
        print(f"{len(proposed)} change(s) sent for approval: {r['id']}")
