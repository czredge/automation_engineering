"""Worker: post each ticket to chat and link it back. Ack only when both are done.

- manual ack: a message the worker hasn't finished stays in the queue, even if the worker dies
- prefetch 1: take one message at a time, so a crash can only interrupt one
- the chat post uses the message id as an Idempotency-Key, so a redelivered message can't post twice
- 4xx from chat: reject without requeue -> dead-letter queue; 5xx or timeout: requeue and try again
"""
import json, time, requests
from mq import connect, declare
from larkfield import Chat, HelpDesk
chat, hd = Chat(), HelpDesk()

def handle(ch, method, props, body):
    t = json.loads(body)
    print(f"working on HD-{t['id']}{' (redelivered)' if method.redelivered else ''}...", flush=True)
    try:
        url = chat.post("it-ops", {"text": f"[{t['priority'].upper()}] HD-{t['id']}: {t['title']}", "author": "helpdesk-bot"},
                        idempotency_key=props.message_id)["url"]
        time.sleep(3)                                                     # the slow part: other lookups, then the link back
        hd.request("PATCH", f"/tickets/{t['id']}", json={"chat_url": url})
        ch.basic_ack(method.delivery_tag)
        print(f"done HD-{t['id']}: {url}", flush=True)
    except requests.HTTPError as e:
        if e.response.status_code < 500:
            ch.basic_reject(method.delivery_tag, requeue=False)            # to tickets.dead
            print(f"DEAD LETTER HD-{t['id']}: {e.response.status_code}", flush=True)
        else:
            time.sleep(2); ch.basic_nack(method.delivery_tag, requeue=True)
            print(f"requeued HD-{t['id']}: {e.response.status_code}", flush=True)

conn = connect(); ch = conn.channel(); declare(ch)
ch.basic_qos(prefetch_count=1)
ch.basic_consume("tickets", handle, auto_ack=False)
ch.start_consuming()
