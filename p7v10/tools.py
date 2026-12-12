"""The assistant's tools. Reads run straight away; writes are what this lesson is about."""
import json
from larkfield import HelpDesk
from kb_search import search_kb
reader = HelpDesk("report-bot", "tickets:read")
def lookup_ticket(ticket_id: int):
    t = reader.request("GET", f"/tickets/{int(ticket_id)}"); return {k: t[k] for k in ("id", "title", "status", "priority", "requester")}
READ = {"lookup_ticket": lookup_ticket, "search_kb": lambda query: search_kb(query)}
def do_write(hd, name, args):            # used only with the ai-assistant client (tickets:update)
    if name == "add_comment": return hd.request("POST", f"/tickets/{int(args['ticket_id'])}/comments", json={"author": "ai-assistant", "text": args["comment"]})
    if name == "set_status": return {k: v for k, v in hd.request("PATCH", f"/tickets/{int(args['ticket_id'])}", json={"status": args["status"]}).items() if k in ("id", "status")}
    if name == "set_triage": return {k: v for k, v in hd.request("PATCH", f"/tickets/{int(args['ticket_id'])}", json={"priority": args["priority"], "assignee": args["assignee"]}).items() if k in ("id", "priority", "assignee")}
    raise ValueError(f"unknown write {name}")
P = lambda props, req: {"type": "object", "properties": props, "required": req, "additionalProperties": False}
SPEC = [{"type": "function", "function": {"name": "lookup_ticket", "description": "Get a ticket by number.", "parameters": P({"ticket_id": {"type": "integer"}}, ["ticket_id"])}},
        {"type": "function", "function": {"name": "search_kb", "description": "Search the IT knowledge base.", "parameters": P({"query": {"type": "string"}}, ["query"])}},
        {"type": "function", "function": {"name": "add_comment", "description": "Add a comment to a ticket.", "parameters": P({"ticket_id": {"type": "integer"}, "comment": {"type": "string"}}, ["ticket_id", "comment"])}},
        {"type": "function", "function": {"name": "set_status", "description": "Change a ticket's status.", "parameters": P({"ticket_id": {"type": "integer"}, "status": {"enum": ["open", "in_progress", "resolved"]}}, ["ticket_id", "status"])}}]
