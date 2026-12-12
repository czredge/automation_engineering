"""Take a token the way the offboarding job does, and see what else it's good for."""
from larkfield import HelpDesk
hd = HelpDesk()                     # exactly what job_assets.py does: client "integration", scope "tickets:read tickets:write"
hd.request("GET", "/tickets", params={"limit": 1})
print("token scopes:", hd.scope)
print("read every ticket:   ", len(hd.request("GET", "/tickets", params={"limit": 100})["items"]), "on the first page")
print("register a webhook:  ", hd.request("POST", "/webhooks", json={"url": "http://localhost:9999/", "secret": "x"}))
