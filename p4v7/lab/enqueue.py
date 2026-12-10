"""Hub side: accept each event into the queue and return at once. Chat being down doesn't matter yet."""
import json
from queue_lib import q, put
c = q()
for line in open("events.jsonl"):
    e = json.loads(line); put(c, e["id"], line)
print("queued:", c.execute("SELECT count(*) FROM messages WHERE state = 'ready'").fetchone()[0])
