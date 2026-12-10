"""Which version of the workflow did a run use? python inflight.py <execution id>  (v2 has a 'Refused?' step, v1 doesn't)"""
import sys
from n8n_api import call
e = call("GET", f"/executions/{sys.argv[1]}", params={"includeData": "true"})
names = [n["name"] for n in e["workflowData"]["nodes"]]
print(f"run #{e['id']} ({e['status']}), started {e['startedAt'][11:19]}: ran with {'v2' if 'Refused?' in names else 'v1'} ({len(names)} steps)")
