"""Small helper for n8n's public API (lab instance on localhost:5678)."""
import json, sys, requests
BASE = "http://localhost:5678/api/v1"
H = {"X-N8N-API-KEY": open("/srv/auto-lab/secrets/n8n-api-key").read().strip()}
def call(method, path, **kw):
    r = requests.request(method, BASE + path, headers=H, timeout=30, **kw)
    if r.status_code >= 400: print(r.status_code, r.text[:400]); r.raise_for_status()
    return r.json() if r.text else {}
if __name__ == "__main__":
    print(json.dumps(call(sys.argv[1], sys.argv[2], json=json.loads(sys.argv[3]) if len(sys.argv) > 3 else None), indent=1)[:3000])
