import requests
TOKEN = open("/srv/auto-lab/secrets/dir-svc-offboarding").read().strip()
def directory(method, path, event=None, **kw):
    """event: the HR event this call is for; its id and who sent it go to the directory's audit log."""
    h = {"Authorization": f"Bearer {TOKEN}"}
    if event: h |= {"X-On-Behalf-Of": event.get("requested_by") or "", "X-Request-Id": "hr:" + event["event_id"], "X-Reason": event["type"]}
    r = requests.request(method, "http://localhost:8100" + path, headers=h, timeout=10, **kw)
    r.raise_for_status(); return r.json() if r.text else None
