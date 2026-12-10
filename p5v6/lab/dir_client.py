import requests
TOKEN = open("/srv/auto-lab/secrets/directory-token").read().strip()
def directory(method, path, **kw):
    r = requests.request(method, "http://localhost:8100" + path, headers={"Authorization": f"Bearer {TOKEN}"}, timeout=10, **kw)
    r.raise_for_status(); return r.json() if r.text else None
