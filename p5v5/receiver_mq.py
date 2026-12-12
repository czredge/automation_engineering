"""Webhook receiver that hands each verified ticket to RabbitMQ and answers at once."""
import hmac, hashlib, json, pathlib, time, pika
from fastapi import FastAPI, Request, Header, HTTPException
from mq import connect, declare

SECRET = pathlib.Path("webhook-secret").read_bytes().strip()
app = FastAPI()

@app.post("/hooks/tickets", status_code=202)
async def hook(request: Request, x_signature: str = Header(""), x_timestamp: str = Header("")):
    body = await request.body()
    expected = "sha256=" + hmac.new(SECRET, x_timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, x_signature) or abs(time.time() - int(x_timestamp)) > 300:
        raise HTTPException(401, "bad or old signature")
    t = json.loads(body)["ticket"]
    conn = connect(); ch = conn.channel(); declare(ch); ch.confirm_delivery()          # wait for the broker to say "stored"
    ch.basic_publish("", "tickets", json.dumps(t), pika.BasicProperties(delivery_mode=2, message_id=f"ticket-{t['id']}"))
    conn.close()
    print(f"queued HD-{t['id']} [{t['priority']}]", flush=True)
    return {"queued": True}
