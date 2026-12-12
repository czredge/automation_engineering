"""Small clients for the lab's help desk and chat APIs (fictional Larkfield systems)."""
import json, time, requests

SECRETS = "/srv/auto-lab/secrets"

class HelpDesk:
    """OAuth 2.0 client credentials; renews the token before it expires (see the authentication lesson)."""
    def __init__(self, client_id, scope, base="http://localhost:8200"):   # no default: every caller names its own client and asks only for what it needs
        self.base, self.client_id, self.scope = base, client_id, scope
        self.secret = json.load(open(f"{SECRETS}/ticketing-clients.json"))[client_id]["secret"]
        self.http, self.token, self.expires_at = requests.Session(), None, 0.0

    def request(self, method, path, **kw):
        if time.time() > self.expires_at - 10:
            r = self.http.post(f"{self.base}/oauth/token", timeout=10, data={"grant_type": "client_credentials",
                               "client_id": self.client_id, "client_secret": self.secret, "scope": self.scope})
            r.raise_for_status(); b = r.json()
            self.token, self.expires_at = b["access_token"], time.time() + b["expires_in"]
        r = self.http.request(method, self.base + path, headers={"Authorization": f"Bearer {self.token}"}, timeout=10, **kw)
        r.raise_for_status()
        return r.json()

class Chat:
    def __init__(self, base="http://localhost:8300"):
        self.base, self.http = base, requests.Session()
        self.http.headers["Authorization"] = "Bearer " + open(f"{SECRETS}/chat-bot-token").read().strip()

    def post(self, channel, body, idempotency_key=None):
        h = {"Idempotency-Key": idempotency_key} if idempotency_key else {}
        r = self.http.post(f"{self.base}/api/channels/{channel}/messages", json=body, headers=h, timeout=10)
        r.raise_for_status()
        return r.json()
