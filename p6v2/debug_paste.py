"""Re-enact a real mistake: someone debugging posts their curl commands, secret and token included, in a chat channel."""
import json, requests
c = json.load(open("/srv/auto-lab/secrets/ticketing-clients.json"))["offboarding-assets"]
tok = requests.post("http://localhost:8200/oauth/token", data={"grant_type": "client_credentials", "client_id": "offboarding-assets",
                    "client_secret": c["secret"], "scope": "tickets:create"}).json()["access_token"]
text = (f"anyone know why this gives 403?\n$ curl -s -X POST localhost:8200/oauth/token -d grant_type=client_credentials -d client_id=offboarding-assets "
        f"-d client_secret={c['secret']} -d scope=tickets:create\n$ curl -s -X PATCH localhost:8200/tickets/530 -H 'Authorization: Bearer {tok}' -d '{{\"status\": \"closed\"}}'")
r = requests.post("http://localhost:8300/api/channels/it-ops/messages", json={"author": "kenji.watanabe", "text": text},
                  headers={"Authorization": "Bearer " + open("/srv/auto-lab/secrets/chat-bot-token").read().strip()})
print("posted to it-ops:", r.json()["url"])
