"""Map a help desk ticket to a chat message, validating both sides against their schemas.

  python map_ticket.py <ticket id>...       map tickets from the API (prints, doesn't post)
  python map_ticket.py --file ticket.json   map a ticket saved as JSON
  add --post to send valid messages to chat
"""
import sys, json
from jsonschema import Draft202012Validator, FormatChecker
from larkfield import HelpDesk, Chat

TICKET = Draft202012Validator(json.load(open("ticket.schema.json")), format_checker=FormatChecker())
MESSAGE = Draft202012Validator(json.load(open("chat-message.schema.json")))
CHANNEL = {"urgent": "helpdesk-urgent", "high": "helpdesk-urgent", "normal": "it-ops", "low": "it-ops"}
LINK = "http://localhost:8200/tickets/{id}"
MAX = 4000

def problems(validator, doc):
    def say(e):   # long values make long messages: show the rule and the size instead
        if isinstance(e.instance, str) and len(e.instance) > 80:
            return f"{len(e.instance)} characters, fails {e.validator}: {e.validator_value}"
        return e.message
    return [f"{'/'.join(map(str, e.absolute_path)) or '(top)'}: {say(e)}" for e in validator.iter_errors(doc)]

def to_chat(t):
    desc = t.get("description") or "(no description)"
    head = (f"[{t['priority'].upper()}] HD-{t['id']}: {t['title']}\n"
            f"Requester: {t['requester']}   Assigned to: {t.get('assignee') or 'nobody yet'}\n")
    tail = f"\nFull ticket: {LINK.format(id=t['id'])}"
    room = MAX - len(head) - len(tail)
    if len(desc) > room:
        desc = desc[:room - 40].rstrip() + f"\n… ({len(desc) - room + 40} more characters in the ticket)"
    return {"channel": CHANNEL[t["priority"]], "message": {"author": "helpdesk-bot", "text": head + desc + tail},
            "idempotency_key": f"ticket-{t['id']}-created"}

def handle(t, post):
    if errs := problems(TICKET, t):
        print(f"HD-{t.get('id')}: REJECTED input:", *errs, sep="\n  "); return
    msg = to_chat(t)
    if errs := problems(MESSAGE, msg):
        print(f"HD-{t['id']}: REJECTED output:", *errs, sep="\n  "); return
    print(f"HD-{t['id']}: ok -> #{msg['channel']} ({len(msg['message']['text'])} chars)")
    if post:
        r = Chat().post(msg["channel"], msg["message"], msg["idempotency_key"])
        print(f"  posted: {r['url']}")

if __name__ == "__main__":
    args, post = [a for a in sys.argv[1:] if a != "--post"], "--post" in sys.argv
    if args[0] == "--file":
        handle(json.load(open(args[1])), post)
    else:
        hd = HelpDesk()
        for tid in map(int, args):
            handle(hd.request("GET", f"/tickets/{tid}"), post)
