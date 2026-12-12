"""Queues for the access-request process. Everything is published to the "access" exchange:
routing key provision -> access.provision (approved requests), audit -> access.audit (every action). Refused or failed -> access.dead."""
import json, os, pathlib, time, pika
AMQP_HOST = os.environ.get("AMQP_HOST", "localhost")
AMQP_USER = os.environ.get("AMQP_USER")                 # unset: the broker's default login (lab only)
def connect():
    creds = pika.PlainCredentials(AMQP_USER, open(os.environ["AMQP_PASSWORD_FILE"]).read().strip()) if AMQP_USER else pika.ConnectionParameters.DEFAULT_CREDENTIALS
    conn = pika.BlockingConnection(pika.ConnectionParameters(AMQP_HOST, credentials=creds)); ch = conn.channel()
    if os.environ.get("AMQP_SETUP", "1") == "0":         # least privilege: setup created the queues; a worker may not declare anything,
        return conn, ch                                   # not even passively (that needs configure). Consuming fails clearly if a queue is missing.
    ch.queue_declare("access.dead", durable=True)
    ch.queue_declare("access.provision", durable=True, arguments={"x-dead-letter-exchange": "", "x-dead-letter-routing-key": "access.dead"})
    ch.queue_declare("access.audit", durable=True)
    ch.exchange_declare("access", "direct", durable=True)
    ch.queue_bind("access.provision", "access", "provision"); ch.queue_bind("access.audit", "access", "audit")
    return conn, ch
def run(conn, heartbeat_file):
    """Serve messages forever, touching a heartbeat file every few seconds while the broker connection works (the health check reads it)."""
    hb = pathlib.Path(heartbeat_file)
    while True:
        conn.process_data_events(time_limit=5)
        hb.touch()
def audit(ch, request_id, action, actor, detail=""):
    rec = {"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "request_id": request_id, "action": action, "actor": actor, "detail": detail}
    ch.basic_publish("access", "audit", json.dumps(rec), pika.BasicProperties(delivery_mode=2))
