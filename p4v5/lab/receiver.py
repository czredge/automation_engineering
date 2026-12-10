"""Webhook receiver: signature, freshness, no replays, answer fast.

- HMAC-SHA256 over "<timestamp>.<raw body>" with the shared secret, compared in constant time
- the timestamp must be within 5 minutes, so an old captured request can't be sent again later
- each signature is accepted once (remembered in seen.txt), so a fresh replay is refused too
- the event is written to events.jsonl and the help desk gets 202 at once; work happens elsewhere
"""
import hmac, hashlib, json, pathlib, time
from fastapi import FastAPI, Request, Header, HTTPException
app = FastAPI()
SECRET = pathlib.Path("webhook-secret").read_text().encode()
TOLERANCE = 300
SEEN = pathlib.Path("seen.txt"); SEEN.touch()
seen = set(SEEN.read_text().split())

def reject(why):
    print(f"REJECTED: {why}", flush=True)
    raise HTTPException(401, why)

@app.post("/hooks/tickets", status_code=202)
async def ticket_event(request: Request, x_signature: str = Header(""), x_timestamp: str = Header("")):
    body = await request.body()
    expected = "sha256=" + hmac.new(SECRET, x_timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, x_signature): reject("bad signature")
    age = time.time() - int(x_timestamp)
    if abs(age) > TOLERANCE: reject(f"too old ({age:.0f} s)")
    if x_signature in seen: reject("already delivered (replay)")
    seen.add(x_signature)
    with SEEN.open("a") as f: f.write(x_signature + "\n")
    pathlib.Path("last-delivery.json").write_text(json.dumps(   # kept for the lab's replay test only
        {"headers": {"X-Signature": x_signature, "X-Timestamp": x_timestamp}, "body": body.decode()}))
    event = json.loads(body)
    with open("events.jsonl", "a") as f: f.write(json.dumps(event) + "\n")
    t = event["ticket"]
    print(f"ACCEPTED HD-{t['id']} [{t['priority']}] {t['title']}", flush=True)
    return {"queued": True}
