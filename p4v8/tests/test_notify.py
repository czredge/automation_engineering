"""Tests for notify.py against mocked APIs: no real help desk or chat needed."""
import json, pytest, requests, responses
from notify import notify

HD, CHAT = "http://localhost:8200", "http://localhost:8300"
TICKET = json.load(open("tests/fixtures/ticket-9.json"))      # recorded from the real API

def ticket(**changes):
    return {**TICKET, **changes}

@pytest.fixture
def mocked():
    with responses.RequestsMock() as r:          # any request not mocked here fails the test
        r.post(f"{HD}/oauth/token", json={"access_token": "test", "token_type": "Bearer", "expires_in": 300, "scope": "tickets:read"})
        yield r

def chat_url(channel): return f"{CHAT}/api/channels/{channel}/messages"

def test_urgent_ticket_goes_to_urgent_channel(mocked):
    mocked.get(f"{HD}/tickets/9", json=ticket())
    mocked.post(chat_url("helpdesk-urgent"), json={"id": 1, "url": "x"}, status=201)
    notify(9, pause=0)
    sent = mocked.calls[-1].request
    assert json.loads(sent.body)["text"].startswith("[URGENT] HD-9:")
    assert sent.headers["Idempotency-Key"] == "ticket-9-created"

def test_normal_ticket_goes_to_it_ops(mocked):
    mocked.get(f"{HD}/tickets/9", json=ticket(priority="normal"))
    mocked.post(chat_url("it-ops"), json={"id": 1, "url": "x"}, status=201)
    notify(9, pause=0)

def test_chat_down_twice_then_up(mocked):
    mocked.get(f"{HD}/tickets/9", json=ticket())
    mocked.post(chat_url("helpdesk-urgent"), status=503)
    mocked.post(chat_url("helpdesk-urgent"), status=503)
    mocked.post(chat_url("helpdesk-urgent"), json={"id": 1, "url": "x"}, status=201)
    assert notify(9, pause=0)["id"] == 1
    assert len([c for c in mocked.calls if "/channels/" in c.request.url]) == 3

def test_chat_down_gives_up_after_three_tries(mocked):
    mocked.get(f"{HD}/tickets/9", json=ticket())
    mocked.post(chat_url("helpdesk-urgent"), status=503)
    with pytest.raises(requests.HTTPError):
        notify(9, pause=0)
    assert len([c for c in mocked.calls if "/channels/" in c.request.url]) == 3

def test_chat_timeout_is_retried(mocked):
    mocked.get(f"{HD}/tickets/9", json=ticket())
    mocked.post(chat_url("helpdesk-urgent"), body=requests.ReadTimeout("slow"))
    mocked.post(chat_url("helpdesk-urgent"), json={"id": 2, "url": "x"}, status=201)
    assert notify(9, pause=0)["id"] == 2

def test_bad_request_is_not_retried(mocked):
    mocked.get(f"{HD}/tickets/9", json=ticket())
    mocked.post(chat_url("helpdesk-urgent"), json={"detail": "text too long"}, status=422)
    with pytest.raises(requests.HTTPError):
        notify(9, pause=0)
    assert len([c for c in mocked.calls if "/channels/" in c.request.url]) == 1
