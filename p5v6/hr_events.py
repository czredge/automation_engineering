"""HR events on RabbitMQ: one fanout exchange, one queue per cleanup job (each job gets its own copy of every event)."""
import json, pika
QUEUES = ["cleanup.account", "cleanup.groups", "cleanup.assets"]
def connect():
    conn = pika.BlockingConnection(pika.ConnectionParameters("localhost")); ch = conn.channel()
    ch.exchange_declare("hr.events", "fanout", durable=True)
    for q in QUEUES:
        ch.queue_declare(q, durable=True); ch.queue_bind(q, "hr.events")
    return conn, ch
def consume(queue, handle):
    conn, ch = connect(); ch.basic_qos(prefetch_count=1)
    def cb(ch, method, props, body):
        event = json.loads(body)
        if event["type"] == "employee.left":
            handle(event)
        ch.basic_ack(method.delivery_tag)
    ch.basic_consume(queue, cb); ch.start_consuming()
