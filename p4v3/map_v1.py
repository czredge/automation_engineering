"""First try: map a help desk ticket to a chat message."""
import sys, json
from larkfield import HelpDesk

CHANNEL = {"high": "helpdesk-urgent", "normal": "it-ops", "low": "it-ops"}

def to_chat(t):
    return {
        "channel": CHANNEL[t["priority"]],
        "message": {"author": "helpdesk-bot",
                    "text": f"[{t['priority'].upper()}] HD-{t['id']}: {t['title']}\n"
                            f"Requester: {t['requester']}  Assigned to: {t['assignee']}\n{t['description']}"},
    }

if __name__ == "__main__":
    hd = HelpDesk()
    for tid in map(int, sys.argv[1:]):
        print(json.dumps(to_chat(hd.request("GET", f"/tickets/{tid}")))[:150])
