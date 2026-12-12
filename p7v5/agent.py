"""An agent that drafts a resolution for a ticket. It chooses its own steps (look up, search the knowledge base, answer),
but within limits: at most 5 steps, 20 seconds in total, read-only tools. Every step is logged. python agent.py <ticket number>"""
import json, sys, time, uuid
from model import ask
from larkfield import HelpDesk
from kb_search import search_kb
hd = HelpDesk("report-bot", "tickets:read")
def lookup_ticket(ticket_id: int):
    t = hd.request("GET", f"/tickets/{int(ticket_id)}"); return {k: t[k] for k in ("id", "title", "status", "priority", "requester")}
TOOLS = {"lookup_ticket": lookup_ticket, "search_kb": lambda query: search_kb(query)}
SPEC = [{"type": "function", "function": {"name": "lookup_ticket", "description": "Get a ticket by number.", "parameters": {"type": "object", "properties": {"ticket_id": {"type": "integer"}}, "required": ["ticket_id"]}}},
        {"type": "function", "function": {"name": "search_kb", "description": "Search the IT knowledge base.", "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}}}]
MAX_STEPS, MAX_SECONDS = 5, 20
def run(ticket):
    rid, start = uuid.uuid4().hex[:6], time.time()
    msgs = [{"role": "system", "content": "You draft resolutions for help desk tickets. Look the ticket up, search the knowledge base, then write a short draft. You can't change tickets."},
            {"role": "user", "content": f"Draft a resolution for HD-{ticket}."}]
    log = open("steps.jsonl", "a")
    def step(n, action, detail, t0):
        log.write(json.dumps({"run": rid, "ticket": ticket, "step": n, "action": action, "detail": detail[:140], "ms": int((time.time() - t0) * 1000)}) + "\n"); log.flush()
        print(f"step {n}: {action:<14} {detail[:100]}")
    for n in range(1, MAX_STEPS + 1):
        if time.time() - start > MAX_SECONDS: step(n, "STOPPED", f"time limit ({MAX_SECONDS}s): a person takes over", time.time()); return None
        t0 = time.time()
        try: m = ask(msgs, tools=SPEC, timeout=max(1, MAX_SECONDS - (time.time() - start))).choices[0].message
        except Exception as e: step(n, "STOPPED", f"model failed or too slow ({type(e).__name__}): a person takes over", t0); return None
        if not m.tool_calls: step(n, "draft", m.content, t0); return m.content
        msgs.append(m.model_dump(exclude_none=True))
        for c in m.tool_calls:
            args = json.loads(c.function.arguments)
            try: result = TOOLS[c.function.name](**args)
            except Exception as e: result = {"error": str(e)[:150]}
            text = result if isinstance(result, str) else json.dumps(result)
            step(n, c.function.name, f"{json.dumps(args)} -> {text.splitlines()[0]}", t0)
            msgs.append({"role": "tool", "tool_call_id": c.id, "content": text})
    step(MAX_STEPS + 1, "STOPPED", f"step limit ({MAX_STEPS}): a person takes over", time.time()); return None
if __name__ == "__main__":
    d = run(int(sys.argv[1]))
    if d: print("\n" + d)
