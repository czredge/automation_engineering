"""Send parked events back to the queue they came from, after the cause is fixed. python replay_dead.py"""
import pika
from hr_events import connect
conn, ch = connect(); n = 0
while True:
    m, props, body = ch.basic_get("cleanup.dead")
    if not m: break
    ch.basic_publish("", props.headers["queue"], body, pika.BasicProperties(delivery_mode=2)); ch.basic_ack(m.delivery_tag); n += 1
print(f"replayed {n} event(s)"); conn.close()
