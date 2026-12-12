"""Worker: deliver queued messages to chat. 5xx: retry later with backoff. 4xx: dead letter (retrying won't help)."""
import json, time, requests
from queue_lib import q
from larkfield import Chat
c, chat, MAX_TRIES = q(), Chat(), 6
while True:
    row = c.execute("SELECT id, body, tries FROM messages WHERE state = 'ready' AND next_try <= ? ORDER BY next_try LIMIT 1", (time.time(),)).fetchone()
    if not row:
        if c.execute("SELECT count(*) FROM messages WHERE state = 'ready'").fetchone()[0] == 0: break
        time.sleep(0.5); continue
    mid, body, tries = row; e = json.loads(body)
    try:
        chat.post(e["channel"], {"text": e["text"], "author": "helpdesk-bot"}, idempotency_key=mid)
        c.execute("UPDATE messages SET state = 'done', tries = ? WHERE id = ?", (tries + 1, mid)); print(f"{mid}: delivered (try {tries + 1})")
    except requests.HTTPError as err:
        code, why = err.response.status_code, err.response.json()["detail"]
        if code < 500 or tries + 1 >= MAX_TRIES:
            c.execute("UPDATE messages SET state = 'dead', tries = ?, last_error = ? WHERE id = ?", (tries + 1, f"{code} {why}", mid))
            print(f"{mid}: DEAD LETTER ({code} {why})")
        else:
            wait = 2 ** tries
            c.execute("UPDATE messages SET tries = ?, next_try = ?, last_error = ? WHERE id = ?", (tries + 1, time.time() + wait, f"{code} {why}", mid))
            print(f"{mid}: {code}, retry in {wait} s")
for state, n in c.execute("SELECT state, count(*) FROM messages GROUP BY state"): print(f"  {state}: {n}")
