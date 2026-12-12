"""Retry a failed n8n execution: python retry.py <execution id>"""
import sys
from n8n_api import call
r = call("POST", f"/executions/{sys.argv[1]}/retry", json={"loadWorkflow": True})
print(f"retried #{sys.argv[1]} as #{r.get('id')}: {r.get('status')}")
