"""Publish an approval that nobody approved - as a buggy script or someone with queue access might. python forge.py <username> <group> [bad-signature]"""
import json, sys, time, pika
from access_mq import connect
conn, ch = connect()
m = {"request_id": "AR-999", "username": sys.argv[1], "group": sys.argv[2], "approved_by": "dana.kim", "approved_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
if len(sys.argv) > 3: m["signature"] = sys.argv[3]
ch.basic_publish("access", "provision", json.dumps(m), pika.BasicProperties(delivery_mode=2))
print("published:", json.dumps(m)); conn.close()
