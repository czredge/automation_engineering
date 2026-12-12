"""HR events on RabbitMQ: one fanout exchange, one queue per cleanup job (each job gets its own copy of every event)."""
import json, pika
QUEUES = ["cleanup.account", "cleanup.groups", "cleanup.assets"]
class Permanent(Exception):
    """An event this job can never handle as it is (bad data, a 4xx answer). Retrying won't help: park it, keep going."""
def connect():
    conn = pika.BlockingConnection(pika.ConnectionParameters("localhost")); ch = conn.channel()
    ch.exchange_declare("hr.events", "fanout", durable=True)
    for q in QUEUES:
        ch.queue_declare(q, durable=True); ch.queue_bind(q, "hr.events")
    ch.queue_declare("cleanup.dead", durable=True)
    return conn, ch
def consume(queue, handle):
    conn, ch = connect(); ch.basic_qos(prefetch_count=1)
    def cb(ch, method, props, body):
        event = json.loads(body)
        try:
            if event["type"] == "employee.left": handle(event)
        except Permanent as e:                     # park it in cleanup.dead with the reason, and carry on with the next event
            ch.basic_publish("", "cleanup.dead", body, pika.BasicProperties(delivery_mode=2, headers={"queue": queue, "error": str(e)[:300]}))
            print(json.dumps({"job": queue, "action": "dead-lettered", "event_id": event.get("event_id"), "error": str(e)[:200]}), flush=True)
        ch.basic_ack(method.delivery_tag)
    ch.basic_consume(queue, cb); ch.start_consuming()
