"""Start the MCP server like any client would, and list what it offers."""
import asyncio, json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
SERVER = StdioServerParameters(command="python", args=["tickets_mcp.py"])
async def main():
    async with stdio_client(SERVER) as (r, w), ClientSession(r, w) as s:
        info = await s.initialize()
        print("server:", info.server_info.name)
        for t in (await s.list_tools()).tools:
            print(f"tool  {t.name}({', '.join(t.input_schema['properties'])})  read-only={t.annotations.read_only_hint}  {t.description.splitlines()[0]}")
        for res in (await s.list_resources()).resources: print(f"resource  {res.uri}  {res.description}")
        print("call get_ticket(512):", json.dumps(json.loads((await s.call_tool("get_ticket", {"ticket_id": 512})).content[0].text)))
        print("read helpdesk://summary:", json.dumps(json.loads((await s.read_resource("helpdesk://summary")).contents[0].text)))
asyncio.run(main())
