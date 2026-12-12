"""Pre-deploy check: can this worker's login connect and subscribe to its queue? (Takes nothing: closes before acking.)
python check_login.py <queue>"""
import sys
from access_mq import connect
conn, ch = connect()
ch.basic_qos(prefetch_count=0); tag = ch.basic_consume(sys.argv[1], lambda *a: None); ch.basic_cancel(tag)
conn.close(); print(f"ok: {sys.argv[1]}")
