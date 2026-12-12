# P4-V8 · Testing Integrations

Stage 4 · Apis and Integration · Lesson 47 of 88

*Test an integration that posts help desk tickets to chat, without touching either system. The first run fails on a forgotten login call; the next finds a real bug, retrying a request that can never succeed. Then contract tests check the mocks still match the real APIs.*

**Video:** this lesson's video is linked from chapter P4-V8 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Write tests that run your integration against a mock API, including timeouts and errors.

## Before you start

**Builds on:** P4-V3 (the mapping), P4-V4 (retries and timeouts), P2-V5 (CI)

**Before you start:** Lab folder `p4v8`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`larkfield.py`](larkfield.py)
- [`notify.py`](notify.py)
- [`pytest.ini`](pytest.ini)
- [`tests/conftest.py`](tests/conftest.py)
- [`tests/fixtures/ticket-9.json`](tests/fixtures/ticket-9.json)
- [`tests/test_contract.py`](tests/test_contract.py)
- [`tests/test_notify.py`](tests/test_notify.py)
- [`ticket.schema.json`](ticket.schema.json)

## Steps

1. Install the tools, and run the mocked tests. With `responses`, any call to a URL a test didn't register raises an error, so a test can't reach a real system by accident. 
```
pip install requests pytest responses jsonschema rfc3339-validator
python -m pytest -v
```
2. List every way `notify.py` can fail: help desk down, ticket missing, chat 503, chat timeout, chat 422. Mark which ones a test covers.
3. Before each failure test runs, write down how many calls you expect. Then run it; a surprise means a retry bug. Fix what the tests find.
4. Add a test for a ticket with priority `critical`, decide what should happen, and make the code do it.
5. Run the contract tests against the lab's help desk and chat: 
```
python -m pytest -m live -o addopts=''
```
6. Make the CI pipeline run the mocked tests on every change, and the live tests once a night.

## You're done when

- [ ] The mocked tests run with no network, in well under a second.
- [ ] There's a test for chat down, chat slow, and chat refusing the message, each with its call count.
- [ ] A 422 isn't retried, and the contract tests pass against the lab.

## If it doesn't work

- **Every test fails with a connection refused by `responses`.** The OAuth token request isn't mocked. Register the token endpoint in a shared fixture, as the lesson does.
- **The 422 test shows several calls.** The code retries client errors. Retry only 429, 5xx, and timeouts.

## About this kit

Tests for a small integration (`notify.py`: fetch a ticket, map it, post it to chat, retry when chat fails), run against mocked APIs, plus contract tests that check the mocks still match the real lab APIs.

```bash
pip install requests pytest responses jsonschema rfc3339-validator
python -m pytest -v                         # mocked: no network needed, runs in well under a second
python -m pytest -m live -o addopts=''      # contract tests against the lab's help desk and chat
```

| File | What it is |
|---|---|
| `notify.py` | the integration under test |
| `tests/test_notify.py` | happy paths, chat down then up, chat down for good, a timeout, a 422 that must not be retried |
| `tests/test_contract.py` | the recorded fixture matches our schema; the real APIs still return the same shape |
| `tests/fixtures/ticket-9.json` | a ticket recorded from the real API |
| `pytest.ini` | live tests are skipped unless asked for |
| `WORKSHEET.md` | the task |

`responses` blocks every request you didn't mock, so a test can never reach a real system by accident. All data is fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p4v7](../p4v7/) · [All lessons](../README.md) · [p4v9 →](../p4v9/)
