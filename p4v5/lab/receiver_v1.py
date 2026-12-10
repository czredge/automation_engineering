"""First try: a webhook receiver that believes whatever it's sent."""
import json
from fastapi import FastAPI, Request
app = FastAPI()

@app.post("/hooks/tickets")
async def ticket_event(request: Request):
    event = await request.json()
    t = event["ticket"]
    print(f"NEW TICKET HD-{t['id']} [{t['priority']}] {t['title']}", flush=True)
    return {"ok": True}
