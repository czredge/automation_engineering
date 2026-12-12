"""Second try: check the HMAC signature before believing anything."""
import hmac, hashlib, json, pathlib
from fastapi import FastAPI, Request, Header, HTTPException
app = FastAPI()
SECRET = pathlib.Path("webhook-secret").read_text().encode()

@app.post("/hooks/tickets")
async def ticket_event(request: Request, x_signature: str = Header(""), x_timestamp: str = Header("")):
    body = await request.body()                       # the raw bytes, exactly as sent
    expected = "sha256=" + hmac.new(SECRET, x_timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, x_signature):  # constant-time compare
        print("REJECTED: bad signature", flush=True)
        raise HTTPException(401, "bad signature")
    pathlib.Path("last-delivery.json").write_text(json.dumps({"headers": {"X-Signature": x_signature, "X-Timestamp": x_timestamp}, "body": body.decode()}))
    t = json.loads(body)["ticket"]
    print(f"NEW TICKET HD-{t['id']} [{t['priority']}] {t['title']}", flush=True)
    return {"ok": True}
