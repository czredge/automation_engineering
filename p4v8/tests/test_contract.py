"""Contract tests: do our mocks still look like the real APIs? Run against the lab: pytest -m live"""
import json, pytest, requests
from jsonschema import Draft202012Validator, FormatChecker
from larkfield import HelpDesk, Chat

FIXTURE = json.load(open("tests/fixtures/ticket-9.json"))
SCHEMA = Draft202012Validator(json.load(open("ticket.schema.json")), format_checker=FormatChecker())

def shape(d): return {k: type(v).__name__ for k, v in d.items()}

def test_fixture_matches_our_schema():
    assert list(SCHEMA.iter_errors(FIXTURE)) == []

@pytest.mark.live
def test_real_ticket_has_the_fixture_shape():
    real = HelpDesk("report-bot", "tickets:read").request("GET", "/tickets/9")
    assert shape(real) == shape(FIXTURE)

@pytest.mark.live
def test_real_chat_reply_has_what_notify_uses():
    reply = Chat().post("it-ops", {"text": "contract test, please ignore", "author": "test"}, idempotency_key="contract-test")
    assert {"id", "url"} <= reply.keys()
