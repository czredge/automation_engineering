"""Access assistant: reads an access-request ticket through the MCP server, works out who needs which group (the model),
checks it against the directory, and sends the change to the group's owner for approval. It can't change anything itself.
Every step goes to audit.jsonl; every run sends a heartbeat to the monitor. python access_assistant.py <ticket> [--dry-run]"""
import asyncio, json, os, sys, time, uuid, requests
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import guard
from model import ask
os.environ.setdefault("MODEL_TIMEOUT", "10")
SERVER = StdioServerParameters(command=sys.executable, args=["larkfield_mcp.py"])
PROMPT = open(os.environ.get("ACCESS_PROMPT", "prompt.txt")).read().strip()
SCHEMA = {"type": "object", "properties": {"user": {"type": "string"}, "group": {"type": "string"}, "reason": {"type": "string"}}, "required": ["user", "group", "reason"]}

def audit(run, ticket, step, **d):
    with open("audit.jsonl", "a") as f: f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "actor": "access-assistant", "run": run, "ticket": ticket, "step": step, **d}) + "\n")
async def call(s, name, args):
    out = await s.call_tool(name, args)
    if out.is_error: raise RuntimeError(" ".join(x.text for x in out.content))
    return out.structured_content.get("result", out.structured_content) if out.structured_content else json.loads(out.content[0].text)
def extract(t):
    r = ask([{"role": "system", "content": PROMPT}, {"role": "user", "content": f"Requester: {t['requester']}\nTicket: {t['title']}. {t['description']}"}],
            response_format={"type": "json_schema", "json_schema": {"name": "access", "schema": SCHEMA}})
    return json.loads(r.choices[0].message.content)

async def decide(s, t, run, out=print):
    """Everything up to the proposal. Returns (want, actions, approvers, why_a_person)."""
    n = t["id"]
    if guard.INJECTION.search(t["description"]): return None, [], [], "the ticket contains instructions aimed at the assistant"
    try: want = extract(t)
    except Exception as e: return None, [], [], f"model unavailable ({type(e).__name__})"
    audit(run, n, "extracted", **want, via="model"); out(f"  model     user={want['user']} group={want['group']}")
    catalog = await call(s, "list_requestable_groups", {})
    g = catalog.get(want["group"])
    if not g: return want, [], [], f"couldn't tell which group ('{want['group']}'): ask the requester"
    if not g["requestable"]: return want, [], [], f"{want['group']} can't be requested through the assistant"
    if want["user"] != t["requester"]: return want, [], [], f"access for someone else ({want['user']}): their manager must ask"
    u = await call(s, "get_user", {"username": want["user"]}); audit(run, n, "checked_user", via="mcp", found=u.get("found"), enabled=u.get("enabled"))
    if not u.get("found") or not u.get("enabled"): return want, [], [], f"{want['user']} isn't an enabled directory user"
    if want["group"] in u["groups"]: return want, [], [], f"{want['user']} is already in {want['group']}"
    comment = f"Access to {want['group']} ({g['gives']}) approved by {g['owner']} and added. Sign out and back in to see it."
    actions = [{"tool": "add_to_group", "args": {"ticket_id": n, "user": want["user"], "group": want["group"], "reason": guard.redact(want["reason"])}},
               {"tool": "add_comment", "args": {"ticket_id": n, "comment": comment}},
               {"tool": "set_status", "args": {"ticket_id": n, "status": "resolved"}}]
    return want, actions, [g["owner"]], None

async def handle(ticket, dry_run=False, out=print):
    run = uuid.uuid4().hex[:6]; status = "ok"
    async with stdio_client(SERVER) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        t = await call(s, "get_ticket", {"ticket_id": ticket}); audit(run, ticket, "read", via="mcp")
        out(f"HD-{ticket} \"{t['title']}\" from {t['requester']}")
        want, actions, approvers, person = await decide(s, t, run, out)
    if person:
        status = "failed" if person.startswith("model unavailable") else "ok"
        audit(run, ticket, "to_a_person", reason=person); out(f"  PERSON    {person}")
        if not dry_run:       # tell the desk; a ticket that only went "to a person" in a log goes nowhere
            from larkfield import Chat
            Chat().post("it-ops", {"author": "access-assistant", "text": f"HD-{ticket} \"{t['title']}\" from {t['requester']} needs a person: {person}."},
                        idempotency_key=f"access-person-{ticket}-{person}")
            out("  told      #it-ops")
    elif not dry_run:
        evidence = {"ticket": {k: t[k] for k in ("id", "title", "requester", "status")}, "source": f"model read: {want['user']} → {want['group']}; directory checked via MCP"}
        r = requests.post("http://localhost:8900/request", json={"run": run, "actions": actions, "evidence": evidence, "approvers": approvers},
                          headers={"X-Internal-Token": open("/srv/auto-lab/secrets/approvals-secret").read().strip()}, timeout=10).json()
        audit(run, ticket, "sent_for_approval", approval=r["id"], approvers=approvers); out(f"  approval  {r['id']} to {', '.join(approvers)} in chat: nothing changes until they approve")
    else: out(f"  would ask {', '.join(approvers)} to approve: add {want['user']} to {want['group']}")
    if not dry_run:
        try: requests.post(f"http://localhost:8700/heartbeat/access-assistant", params={"status": status}, timeout=5)
        except requests.RequestException: pass
    return {"want": want, "actions": actions, "person": person}

if __name__ == "__main__":
    asyncio.run(handle(int(sys.argv[1]), dry_run="--dry-run" in sys.argv))
