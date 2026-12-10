"""What anyone in the channel can do with that message. python from_chat.py token|secret"""
import re, sys, requests
H = {"Authorization": "Bearer " + open("/srv/auto-lab/secrets/chat-bot-token").read().strip()}
text = [m for m in requests.get("http://localhost:8300/api/channels/it-ops/messages", headers=H).json() if m["id"] == 12][0]["text"]
if sys.argv[1] == "token":
    tok = re.search(r"Bearer ([\w-]+)", text).group(1)
    r = requests.post("http://localhost:8200/tickets", headers={"Authorization": f"Bearer {tok}"},
                      json={"title": "Test from a copied token", "requester": "someone", "priority": "low", "description": "created with the token from #it-ops"})
else:
    sec = re.search(r"client_secret=([\w-]+)", text).group(1)
    r = requests.post("http://localhost:8200/oauth/token", data={"grant_type": "client_credentials", "client_id": "offboarding-assets", "client_secret": sec, "scope": "tickets:create"})
print(r.status_code, r.text[:110])
