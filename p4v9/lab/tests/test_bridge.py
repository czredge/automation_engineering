"""Bridge tests: receiver checks, and worker failure paths, against mocked APIs and a temporary queue."""
import hashlib, hmac, json, time, pytest, requests, responses
from fastapi.testclient import TestClient
import bridge

HD, CHAT = "http://localhost:8200", "http://localhost:8300"
URGENT = {"id": 7, "title": "Dock door sensor stuck open", "requester": "dana.kim", "priority": "urgent", "status": "open"}

@pytest.fixture(autouse=True)
def temp_queue(tmp_path, monkeypatch):
    monkeypatch.setattr(bridge, "HERE", tmp_path)        # each test gets an empty bridge.db

def signed(ticket, ts=None, secret=bridge.SECRET):
    body = json.dumps({"event": "ticket.created", "ticket": ticket}).encode()
    ts = str(int(ts or time.time()))
    return body, {"X-Timestamp": ts, "X-Signature": "sha256=" + hmac.new(secret, ts.encode() + b"." + body, hashlib.sha256).hexdigest(),
                  "Content-Type": "application/json"}

client = TestClient(bridge.app)

def test_urgent_ticket_is_queued_once():
    body, h = signed(URGENT)
    assert client.post("/hooks/tickets", content=body, headers=h).json() == {"queued": True}
    assert client.post("/hooks/tickets", content=body, headers=h).status_code == 401      # replay

def test_normal_ticket_is_not_queued():
    body, h = signed({**URGENT, "priority": "normal"})
    assert client.post("/hooks/tickets", content=body, headers=h).json() == {"queued": False}

def test_forged_and_old_are_rejected():
    body, h = signed(URGENT, secret=b"guess")
    assert client.post("/hooks/tickets", content=body, headers=h).status_code == 401
    body, h = signed(URGENT, ts=time.time() - 600)
    assert client.post("/hooks/tickets", content=body, headers=h).status_code == 401

@pytest.fixture
def apis():
    with responses.RequestsMock(assert_all_requests_are_fired=False) as r:
        r.post(f"{HD}/oauth/token", json={"access_token": "t", "token_type": "Bearer", "expires_in": 300, "scope": "x"})
        yield r

def queue_urgent():
    bridge.enqueue(bridge.db(), URGENT, "test")

def chat_posts(r): return [c for c in r.calls if "/channels/" in c.request.url]

def test_chat_down_then_up(apis, monkeypatch):
    monkeypatch.setattr(bridge.time, "sleep", lambda s: None)
    monkeypatch.setattr(bridge, "MAX_TRIES", 8)
    queue_urgent()
    apis.post(f"{CHAT}/api/channels/helpdesk-urgent/messages", status=503)
    apis.post(f"{CHAT}/api/channels/helpdesk-urgent/messages", json={"url": "http://chat/m1"}, status=201)
    apis.patch(f"{HD}/tickets/7", json={**URGENT, "chat_url": "http://chat/m1"})
    bridge.db().execute("UPDATE jobs SET next_try = 0")
    t0 = time.time
    monkeypatch.setattr(bridge.time, "time", lambda: t0() + 10_000)      # skip the backoff wait
    bridge.work()
    assert len(chat_posts(apis)) == 2
    assert bridge.db().execute("SELECT state FROM jobs").fetchone()[0] == "done"

def test_help_desk_down_after_post_does_not_post_twice(apis, monkeypatch):
    monkeypatch.setattr(bridge.time, "sleep", lambda s: None)
    t0 = time.time
    monkeypatch.setattr(bridge.time, "time", lambda: t0() + 10_000)
    queue_urgent()
    apis.post(f"{CHAT}/api/channels/helpdesk-urgent/messages", json={"url": "http://chat/m1"}, status=201)
    apis.patch(f"{HD}/tickets/7", status=503)
    apis.patch(f"{HD}/tickets/7", json={**URGENT, "chat_url": "http://chat/m1"})
    bridge.work()
    assert len(chat_posts(apis)) == 1                                  # posted once, linked on the retry

def test_rejected_message_goes_to_dead_letter(apis):
    queue_urgent()
    apis.post(f"{CHAT}/api/channels/helpdesk-urgent/messages", json={"detail": "bad"}, status=422)
    bridge.work()
    assert bridge.db().execute("SELECT state, tries FROM jobs").fetchone() == ("dead", 1)
