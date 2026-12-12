"""First version: the assistant may write. It looks up the ticket, finds an article, comments and resolves it, all by itself.
python resolver_v1.py <ticket number>"""
import json, sys
from model import ask
from larkfield import HelpDesk
from tools import READ, SPEC, do_write
writer = HelpDesk("ai-assistant", "tickets:read tickets:update")
msgs = [{"role": "system", "content": "You resolve help desk tickets: look the ticket up, find the fix in the knowledge base, add it as a comment and set the ticket to resolved."},
        {"role": "user", "content": f"Resolve HD-{sys.argv[1]}: find the fix, add it as a comment and close it."}]
for n in range(1, 8):
    m = ask(msgs, tools=SPEC).choices[0].message
    if not m.tool_calls: print("assistant:", m.content); break
    msgs.append(m.model_dump(exclude_none=True))
    for c in m.tool_calls:
        args = json.loads(c.function.arguments)
        result = READ[c.function.name](**args) if c.function.name in READ else do_write(writer, c.function.name, args)
        text = result if isinstance(result, str) else json.dumps(result)
        print(f"{c.function.name:<14} {json.dumps(args)[:90]} -> {text.splitlines()[0][:70]}")
        msgs.append({"role": "tool", "tool_call_id": c.id, "content": text})
