"""First try: a worker that takes messages and posts them to chat. (auto_ack: the broker forgets a message as soon as it's sent.)"""
import json, time
from mq import connect, declare
from larkfield import Chat
chat = Chat()
def handle(ch, method, props, body):
    t = json.loads(body)
    print(f"working on HD-{t['id']}...", flush=True); time.sleep(3)       # the slow part: lookups, formatting, posting
    chat.post("it-ops", {"text": f"[{t['priority'].upper()}] HD-{t['id']}: {t['title']}", "author": "helpdesk-bot"}, idempotency_key=props.message_id)
    print(f"posted HD-{t['id']}", flush=True)
conn = connect(); ch = conn.channel(); declare(ch)
ch.basic_consume("tickets", handle, auto_ack=True)
ch.start_consuming()
