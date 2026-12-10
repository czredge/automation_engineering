"""List failed runs that haven't been fixed yet (newest first)."""
from n8n_api import call
names = {w["id"]: w["name"] for w in call("GET", "/workflows")["data"]}
for e in call("GET", "/executions", params={"status": "error", "limit": 20})["data"]:
    print(f"#{e['id']} {names.get(e['workflowId'], e['workflowId'])}  started {e['startedAt'][11:19]}  retry of: {e.get('retryOf') or '-'}  retried as: {e.get('retrySuccessId') or '-'}")
