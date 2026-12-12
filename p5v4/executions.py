"""Show the latest n8n executions: status, and the error if there was one."""
import sys
from n8n_api import call
for e in call("GET", "/executions", params={"limit": int(sys.argv[1]) if len(sys.argv) > 1 else 3, "includeData": "true"})["data"]:
    err = (e.get("data") or {}).get("resultData", {}).get("error") or {}
    last = (e.get("data") or {}).get("resultData", {}).get("lastNodeExecuted")
    print(f"#{e['id']} {e['status']:<8} last node: {last}" + (f"  error: {err.get('message')}" if err else ""))
