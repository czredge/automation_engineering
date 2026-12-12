"""Queues for the access-request process. Everything is published to the "access" exchange:
routing key provision -> access.provision (approved requests), audit -> access.audit (every action). Refused or failed -> access.dead."""
import json, time, pika
def connect():
    conn = pika.BlockingConnection(pika.ConnectionParameters("localhost")); ch = conn.channel()
    ch.queue_declare("access.dead", durable=True)
    ch.queue_declare("access.provision", durable=True, arguments={"x-dead-letter-exchange": "", "x-dead-letter-routing-key": "access.dead"})
    ch.queue_declare("access.audit", durable=True)
    ch.exchange_declare("access", "direct", durable=True)
    ch.queue_bind("access.provision", "access", "provision"); ch.queue_bind("access.audit", "access", "audit")
    return conn, ch
def audit(ch, request_id, action, actor, detail=""):
    rec = {"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "request_id": request_id, "action": action, "actor": actor, "detail": detail}
    ch.basic_publish("access", "audit", json.dumps(rec), pika.BasicProperties(delivery_mode=2))
