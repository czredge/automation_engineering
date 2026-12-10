"""Try the offboarding job's help desk client: create a ticket, then try to close it. python try_client.py"""
from larkfield import HelpDesk
import sys; sys.path.insert(0, "../events")
hd = HelpDesk("offboarding-assets", "tickets:create")
t = hd.request("POST", "/tickets", json={"title": "Scope test: please ignore", "requester": "it-automation", "priority": "low", "description": "created by try_client.py"})
print(f"created HD-{t['id']}")
try: hd.request("PATCH", f"/tickets/{t['id']}", json={"status": "closed"}); print("closed it (it shouldn't be able to)")
except Exception as e: print("close:", e)
