"""MCP server for the access assistant: read-only tools over two systems, the help desk and the directory.
It holds two read-only accounts; the assistant never sees a credential and can't change anything through it."""
import json, requests
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations
from larkfield import HelpDesk
hd = HelpDesk("report-bot", "tickets:read")
DIR = ("http://localhost:8100", {"Authorization": "Bearer " + open("/srv/auto-lab/secrets/dir-svc-access-read").read().strip()})
CATALOG = json.load(open("catalog.json"))
server = MCPServer(name="larkfield-access", instructions="Read-only: help desk tickets, directory users, and the groups people can request.")
RO = ToolAnnotations(readOnlyHint=True, openWorldHint=False)

@server.tool(annotations=RO)
def get_ticket(ticket_id: int) -> dict:
    """One help desk ticket, with its description."""
    t = hd.request("GET", f"/tickets/{ticket_id}")
    return {k: t[k] for k in ("id", "title", "description", "status", "requester")}

@server.tool(annotations=RO)
def get_user(username: str) -> dict:
    """A directory user: department, enabled, current groups. {"found": false} if there's no such user."""
    r = requests.get(f"{DIR[0]}/users/{username}", headers=DIR[1], timeout=10)
    if r.status_code == 404: return {"found": False}
    r.raise_for_status(); u = r.json()
    return {"found": True, **{k: u[k] for k in ("username", "department", "enabled", "groups")}}

@server.tool(annotations=RO)
def list_requestable_groups() -> dict:
    """The groups people can ask for, what each gives, and who owns (approves) it."""
    return CATALOG

if __name__ == "__main__":
    server.run("stdio")
