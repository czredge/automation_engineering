"""Send a captured delivery again: as is, or with the body changed ('tamper')."""
import json, sys, requests
d = json.load(open("last-delivery.json"))
body = d["body"]
if "tamper" in sys.argv:
    body = body.replace('"priority": "normal"', '"priority": "urgent"')
r = requests.post("http://localhost:8400/hooks/tickets", data=body.encode(), headers={**d["headers"], "Content-Type": "application/json"})
print(r.status_code, r.text)
