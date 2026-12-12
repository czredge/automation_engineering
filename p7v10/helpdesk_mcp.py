"""MCP server for the triage assistant: read-only tools for tickets and the knowledge base.
It holds the read-only help desk credentials itself; the assistant never sees them."""
import json, math, re
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations
from larkfield import HelpDesk
hd = HelpDesk("report-bot", "tickets:read")
server = MCPServer(name="larkfield-helpdesk", instructions="Read-only access to Larkfield's help desk tickets and IT knowledge base.")
RO = ToolAnnotations(readOnlyHint=True, openWorldHint=False)
IDX = json.load(open("index.json"))["chunks"]
STOP = set("how do i the a an to my what is can for of in on it and we you your with at be are when if".split())
words = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]
DOCS = [words(c["title"] + " " + c["section"] + " " + c["text"]) for c in IDX]

@server.tool(annotations=RO)
def get_ticket(ticket_id: int) -> dict:
    """Get one help desk ticket by its number (512 for HD-512), with its description."""
    t = hd.request("GET", f"/tickets/{ticket_id}")
    return {k: t[k] for k in ("id", "title", "description", "status", "priority", "requester", "assignee")}

@server.tool(annotations=RO)
def search_kb(query: str, limit: int = 3) -> list[dict]:
    """Search the IT knowledge base. Returns the best-matching sections with a match score."""
    n = len(DOCS); q = set(words(query))
    score = lambda d: sum(d.count(w) * math.log(1 + n / (1 + sum(w in x for x in DOCS))) for w in q)
    ranked = sorted(((round(score(d), 1), c) for c, d in zip(IDX, DOCS)), key=lambda p: -p[0])
    return [{"kb": c["kb"], "title": c["title"], "section": c["section"], "text": c["text"], "score": s} for s, c in ranked[:min(limit, 5)] if s > 0]

if __name__ == "__main__":
    server.run("stdio")
