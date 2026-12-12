"""A help desk API client that keeps its own token fresh (OAuth 2.0 client credentials)."""
import json, os, time, requests

class HelpDesk:
    def __init__(self, base, client_id, client_secret, scope, margin=10):
        self.base, self.client_id, self.client_secret, self.scope, self.margin = base, client_id, client_secret, scope, margin
        self.http = requests.Session()
        self.token, self.expires_at = None, 0.0

    def _new_token(self):
        r = self.http.post(f"{self.base}/oauth/token", timeout=10, data={
            "grant_type": "client_credentials", "client_id": self.client_id, "client_secret": self.client_secret, "scope": self.scope})
        r.raise_for_status()
        body = r.json()
        self.token, self.expires_at = body["access_token"], time.time() + body["expires_in"]
        print(f"  (new token, valid {body['expires_in']} s, scope {body['scope']})")

    def request(self, method, path, **kw):
        if time.time() > self.expires_at - self.margin:       # renew a little before it expires
            self._new_token()
        r = self.http.request(method, self.base + path, headers={"Authorization": f"Bearer {self.token}"}, timeout=10, **kw)
        if r.status_code == 401:                              # revoked or expired early: renew once and retry once
            self._new_token()
            r = self.http.request(method, self.base + path, headers={"Authorization": f"Bearer {self.token}"}, timeout=10, **kw)
        r.raise_for_status()
        return r.json()

if __name__ == "__main__":
    c = json.load(open(os.path.expanduser("~/.lab/ticketing-clients.json")))["report-bot"]
    hd = HelpDesk("http://localhost:8200", "report-bot", c["secret"], "tickets:read")
    start = time.time()
    for tid in range(1, 9):
        t = hd.request("GET", f"/tickets/{tid}")
        print(f"{time.time() - start:5.1f}s ticket {tid}: {t['title']}")
        time.sleep(5)
