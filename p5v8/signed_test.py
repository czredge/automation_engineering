"""Test only: publish an approval signed the way the workflow signs it (needs the secret). python signed_test.py <request id> <username> <group>"""
import hmac, hashlib, json, sys, time, pika
from access_mq import connect
m = {"request_id": sys.argv[1], "username": sys.argv[2], "group": sys.argv[3], "approved_by": "test", "approved_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
key = open("/srv/auto-lab/secrets/access-approval-secret").read().strip().encode()
m["signature"] = hmac.new(key, json.dumps(m, separators=(",", ":"), sort_keys=True).encode(), hashlib.sha256).hexdigest()
conn, ch = connect(); ch.basic_publish("access", "provision", json.dumps(m), pika.BasicProperties(delivery_mode=2)); conn.close()
print("published, signed:", m["username"], "->", m["group"])
