"""Post a help desk ticket to chat: fetch it, map it, send it, retrying when chat fails."""
import time, requests
from larkfield import HelpDesk, Chat

CHANNEL = {"urgent": "helpdesk-urgent", "high": "helpdesk-urgent", "normal": "it-ops", "low": "it-ops"}

def to_message(t):
    return {"author": "helpdesk-bot",
            "text": f"[{t['priority'].upper()}] HD-{t['id']}: {t['title']}\nRequester: {t['requester']}"}

def notify(ticket_id, hd=None, chat=None, tries=3, pause=1.0):
    hd, chat = hd or HelpDesk("report-bot", "tickets:read"), chat or Chat()
    t = hd.request("GET", f"/tickets/{ticket_id}")
    channel = CHANNEL[t["priority"]]
    for attempt in range(1, tries + 1):
        try:
            return chat.post(channel, to_message(t), idempotency_key=f"ticket-{t['id']}-created")
        except (requests.HTTPError, requests.Timeout) as e:
            client_error = isinstance(e, requests.HTTPError) and e.response.status_code < 500
            if client_error or attempt == tries: raise          # 4xx: the message is wrong; retrying won't help
            time.sleep(pause * attempt)
