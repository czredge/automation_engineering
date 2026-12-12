"""An MCP server for the lab help desk: read-only tools and one resource.
Any MCP client (an AI app, an IDE, a chat tool) can start it and use it. It holds the help desk credentials itself:
the AI app never sees them, and it can only do what this server offers, with what this account allows."""
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations
from larkfield import HelpDesk
hd = HelpDesk("report-bot", "tickets:read")          # read-only account: even a bug here can't change a ticket
server = MCPServer(name="larkfield-helpdesk", instructions="Read-only access to Larkfield's help desk tickets.")
READ_ONLY = ToolAnnotations(readOnlyHint=True, openWorldHint=False)
FIELDS = ("id", "title", "status", "priority", "requester", "created")

@server.tool(annotations=READ_ONLY)
def get_ticket(ticket_id: int) -> dict:
    """Get one help desk ticket by its number (512 for HD-512)."""
    t = hd.request("GET", f"/tickets/{ticket_id}")
    return {k: t[k] for k in FIELDS}

@server.tool(annotations=READ_ONLY)
def search_tickets(text: str, status: str = "open", limit: int = 10) -> list[dict]:
    """Find tickets whose title contains the text (case-insensitive). status: open, closed or any. At most 25 results."""
    found, cursor = [], 0
    while True:
        page = hd.request("GET", "/tickets", params={"limit": 100, "cursor": cursor})
        found += [{k: t[k] for k in FIELDS} for t in page["items"]
                  if text.lower() in t["title"].lower() and (status == "any" or t["status"] == status)]
        if not page.get("next_cursor"): break
        cursor = page["next_cursor"]
    return found[-min(limit, 25):]

@server.resource("helpdesk://summary", mime_type="application/json")
def summary() -> dict:
    """How many tickets are open, by priority."""
    counts, cursor = {}, 0
    while True:
        page = hd.request("GET", "/tickets", params={"limit": 100, "cursor": cursor})
        for t in page["items"]:
            if t["status"] == "open": counts[t["priority"]] = counts.get(t["priority"], 0) + 1
        if not page.get("next_cursor"): break
        cursor = page["next_cursor"]
    return {"open_by_priority": counts}

if __name__ == "__main__":
    server.run("stdio")
