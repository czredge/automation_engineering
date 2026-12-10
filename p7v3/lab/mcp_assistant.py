"""The assistant, using tools from an MCP server instead of its own. It offers the model only the server's read-only tools,
checks every call, limits the rounds and traces everything. python mcp_assistant.py "<question>" """
import asyncio, json, sys, time
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from model import ask
SERVER = StdioServerParameters(command="python", args=["tickets_mcp.py"])
MAX_ROUNDS = 5
async def main(question):
    async with stdio_client(SERVER) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        tools = [t for t in (await s.list_tools()).tools if t.annotations and t.annotations.read_only_hint]   # our policy: read-only tools only
        spec = [{"type": "function", "function": {"name": t.name, "description": t.description, "parameters": t.input_schema}} for t in tools]
        msgs = [{"role": "system", "content": "You help IT staff with help desk tickets. Use the tools to look things up."}, {"role": "user", "content": question}]
        with open("trace.jsonl", "a") as trace:
            for rnd in range(1, MAX_ROUNDS + 1):
                m = ask(msgs, tools=spec).choices[0].message
                if not m.tool_calls: return m.content
                msgs.append(m.model_dump(exclude_none=True))
                for c in m.tool_calls:
                    t0 = time.time()
                    if c.function.name not in {t.name for t in tools}: res, ok = json.dumps({"error": "no such tool"}), "refused"
                    else:
                        out = await s.call_tool(c.function.name, json.loads(c.function.arguments))   # the server checks the arguments
                        res = "\n".join(x.text for x in out.content); ok = "error" if out.is_error else "ok"
                        if out.structured_content and not out.is_error:
                            sc = out.structured_content; res = json.dumps(sc.get("result", sc))
                    trace.write(json.dumps({"at": time.strftime("%H:%M:%S"), "via": "mcp", "round": rnd, "tool": c.function.name,
                                            "args": c.function.arguments, "outcome": ok, "ms": int((time.time() - t0) * 1000), "result": res[:120]}) + "\n")
                    msgs.append({"role": "tool", "tool_call_id": c.id, "content": res})
            return f"(stopped: no answer after {MAX_ROUNDS} rounds)"
print(asyncio.run(main(sys.argv[1])))
