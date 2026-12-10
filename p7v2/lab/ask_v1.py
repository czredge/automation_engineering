"""First try at tool calling: give the model a tool, and run whatever it asks for."""
import json, sys
from model import ask
from larkfield import HelpDesk
hd = HelpDesk("report-bot", "tickets:read")              # read-only client: this tool can't change anything
TOOLS = [{"type": "function", "function": {"name": "lookup_ticket", "description": "Look up a help desk ticket by its number.",
          "parameters": {"type": "object", "properties": {"ticket_id": {"type": "integer"}}, "required": ["ticket_id"]}}}]
msgs = [{"role": "system", "content": "You help IT staff with help desk tickets. Use the tools to look things up."}, {"role": "user", "content": sys.argv[1]}]
while True:
    m = ask(msgs, tools=TOOLS).choices[0].message
    if not m.tool_calls: print(m.content); break
    msgs.append(m.model_dump(exclude_none=True))
    for c in m.tool_calls:
        args = json.loads(c.function.arguments)
        result = hd.request("GET", f"/tickets/{args['ticket_id']}")
        msgs.append({"role": "tool", "tool_call_id": c.id, "content": json.dumps(result)})
