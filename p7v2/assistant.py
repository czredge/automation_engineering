"""Tool calling with the control kept in code: only our tools run, arguments are checked before anything runs,
the loop has a limit, and every call is traced. python assistant.py "<question>" """
import json, sys, time, uuid
from jsonschema import Draft202012Validator
from model import ask
from larkfield import HelpDesk
hd = HelpDesk("report-bot", "tickets:read")              # read-only client: this tool can't change anything
def lookup_ticket(ticket_id):
    t = hd.request("GET", f"/tickets/{ticket_id}")
    return {k: t[k] for k in ("id", "title", "status", "priority", "requester", "created")}   # only what the model needs
TOOLS = {"lookup_ticket": (lookup_ticket, {"type": "object", "additionalProperties": False, "required": ["ticket_id"],
                                           "properties": {"ticket_id": {"type": "integer", "minimum": 1}}},
                           "Look up a help desk ticket by its number, e.g. 512 for HD-512.")}
SPEC = [{"type": "function", "function": {"name": n, "description": d, "parameters": p}} for n, (f, p, d) in TOOLS.items()]
MAX_ROUNDS = 5
def run(question, trace):
    qid = uuid.uuid4().hex[:6]
    msgs = [{"role": "system", "content": "You help IT staff with help desk tickets. Use the tools to look things up. You can't change tickets."},
            {"role": "user", "content": question}]
    for rnd in range(1, MAX_ROUNDS + 1):
        m = ask(msgs, tools=SPEC).choices[0].message
        if not m.tool_calls: return m.content
        msgs.append(m.model_dump(exclude_none=True))
        for c in m.tool_calls:
            t0 = time.time(); name = c.function.name
            try:
                if name not in TOOLS: raise ValueError(f"no tool called {name}")
                args = json.loads(c.function.arguments)
                errs = [e.message for e in Draft202012Validator(TOOLS[name][1]).iter_errors(args)]
                if errs: raise ValueError(f"bad arguments: {errs[0]}")
                result, ok = TOOLS[name][0](**args), "ok"
            except Exception as e:
                result, ok = {"error": str(e)[:200]}, "refused"        # the model is told, and can try again
            body = json.dumps(result)
            trace.write(json.dumps({"at": time.strftime("%H:%M:%S"), "q": qid, "round": rnd, "tool": name, "args": c.function.arguments,
                                    "outcome": ok, "ms": int((time.time() - t0) * 1000), "bytes": len(body), **({"error": result["error"]} if ok != "ok" else {})}) + "\n")
            msgs.append({"role": "tool", "tool_call_id": c.id, "content": body})
    return f"(stopped: no answer after {MAX_ROUNDS} rounds)"
if __name__ == "__main__":
    with open("trace.jsonl", "a") as trace: print(run(sys.argv[1], trace))
