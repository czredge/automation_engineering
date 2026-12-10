"""Point to point: the moment an event arrives, call chat directly. If chat says no, the event is gone."""
import json, requests
from larkfield import Chat
chat = Chat()
for line in open("events.jsonl"):
    e = json.loads(line)
    try:
        chat.post(e["channel"], {"text": e["text"], "author": "helpdesk-bot"}, idempotency_key=e["id"])
        print(f"{e['id']}: posted")
    except requests.HTTPError as err:
        print(f"{e['id']}: LOST ({err.response.status_code} {err.response.json()['detail']})")
