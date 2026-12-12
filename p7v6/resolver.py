"""The assistant, with an approval gate: reads run, writes are only proposed. At the end, every proposed write
goes to a person in chat as one change set, with the evidence. python resolver.py <ticket number>"""
import json, sys, uuid, requests
from model import ask
from tools import READ, SPEC
WRITES = {"add_comment", "set_status"}
run, proposed, evidence = uuid.uuid4().hex[:6], [], {"source": "no article"}
msgs = [{"role": "system", "content": "You resolve help desk tickets: look the ticket up, find the fix in the knowledge base, add it as a comment and set the ticket to resolved."},
        {"role": "user", "content": f"Resolve HD-{sys.argv[1]}: find the fix, add it as a comment and close it."}]
for n in range(1, 8):
    m = ask(msgs, tools=SPEC).choices[0].message
    if not m.tool_calls: break
    msgs.append(m.model_dump(exclude_none=True))
    for c in m.tool_calls:
        name, args = c.function.name, json.loads(c.function.arguments)
        if name in WRITES:
            proposed.append({"tool": name, "args": args}); text = "Queued for a person's approval; not done yet."
        else:
            result = READ[name](**args); text = result if isinstance(result, str) else json.dumps(result)
            if name == "lookup_ticket": evidence["ticket"] = result
            if name == "search_kb": evidence["source"] = text.splitlines()[0]
        print(f"{name:<14} {json.dumps(args)[:80]} -> {text.splitlines()[0][:70]}")
        msgs.append({"role": "tool", "tool_call_id": c.id, "content": text})
if proposed:
    r = requests.post("http://localhost:8900/request", json={"run": run, "actions": proposed, "evidence": evidence},
                      headers={"X-Internal-Token": open("/srv/auto-lab/secrets/approvals-secret").read().strip()}, timeout=10).json()
    print(f"{len(proposed)} change(s) waiting for approval: {r['id']}")
