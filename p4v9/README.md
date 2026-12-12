# P4-V9 · Stage 4 Project: Connect Ticketing to Chat

Stage 4 · Apis and Integration · Lesson 48 of 88

*Build the whole integration: signed webhooks in, a queue, a worker that posts to chat and links the message back to the ticket, and a reconcile job for anything missed. Then break it: chat fails three times, the receiver goes down, a forged webhook arrives. A check proves every urgent ticket reached chat exactly once.*

**Video:** this lesson's video is linked from chapter P4-V9 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

When a high-priority ticket is created, post it to the team chat channel, and write the chat link back to the ticket, with no lost messages, no duplicates, and forged webhooks rejected.

## Before you start

**Builds on:** All of Stage 4

**Before you start:** Lab folder `p4v9`. Time: about 10–15 hours.

## Files

This folder holds:

- [`SEQUENCE.md`](SEQUENCE.md)
- [`bridge.py`](bridge.py)
- [`check.py`](check.py)
- [`larkfield.py`](larkfield.py)
- [`new_ticket.py`](new_ticket.py)
- [`pytest.ini`](pytest.ini)
- [`tests/conftest.py`](tests/conftest.py)
- [`tests/test_bridge.py`](tests/test_bridge.py)

## Steps

1. Draw the design first: a sequence diagram from ticket to chat message to link back.
2. Write the tests for the failure paths before going live, and run them: 
```
pip install fastapi uvicorn requests pytest responses httpx
python -m pytest -q
```
3. Start the receiver, register it with the help desk (as in P4-V5), and run the worker and the first reconcile: 
```
uvicorn bridge:app --port 8400 &
python bridge.py worker
python bridge.py reconcile <last ticket id before go-live>
```
4. Break it for real: make chat fail, send a forged webhook, and create a ticket while the receiver is stopped. Keep the worker's log.
5. Prove it, then run everything twice and prove it again: 
```
python check.py <first ticket id>
```
6. Hand in the code, the tests and their output, the sequence diagram, the failure evidence, and three sentences: what happens if the worker crashes after posting to chat but before linking the ticket, and why that's safe.

## You're done when

- [ ] The tests cover the failure paths, and pass.
- [ ] The forged webhook was rejected, and the ticket created while the receiver was down was caught by reconcile.
- [ ] `check.py` passes after running everything twice: one message and one link per high or urgent ticket, none for others.

## If it doesn't work

- **A ticket created while the receiver was stopped never arrives.** The help desk doesn't retry webhooks. Only reconcile can find it: run it from its checkpoint.
- **A rerun posts a second message.** Post with an idempotency key, and save the chat URL before linking back, as the worker does.

## About this kit

When a high or urgent ticket is created in the help desk, post it to `#helpdesk-urgent` and write the chat link back to the ticket. No lost messages, no duplicates, forged webhooks rejected.

```bash
pip install fastapi uvicorn requests pytest responses httpx
python -m pytest -q                                    # mocked tests: receiver checks and worker failure paths
uvicorn bridge:app --port 8400 &                       # receiver; register it with the help desk (webhooks lesson)
python bridge.py worker                                # deliver queued tickets (run on a timer, or loop)
python bridge.py reconcile <last ticket id before go-live>   # first time; after that it keeps its own checkpoint
python check.py <first ticket id>                      # prove: one message and a link per high/urgent ticket, none for others
```

| File | What it is |
|---|---|
| `bridge.py` | receiver (signature, age, replay), SQLite queue, worker (post with idempotency key, save URL, link back, retries, dead letters), reconcile |
| `tests/test_bridge.py` | six tests against mocked APIs |
| `check.py` | end-to-end check against the lab |
| `SEQUENCE.md` | the sequence diagram |
| `new_ticket.py`, `larkfield.py` | helpers |

### Hand in

- The code and tests, and the `pytest` output.
- The sequence diagram.
- Failure evidence: the worker's log with chat failing, a forged webhook rejected, a ticket created while the receiver was down and caught by reconcile, and `check.py` passing after running everything twice.
- Three sentences: what happens if the worker crashes after posting to chat but before linking the ticket, and why that's safe.

**Judged on:** no lost or duplicate messages; forged webhooks rejected; tests cover the failure paths. All names and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p4v8](../p4v8/) · [All lessons](../README.md) · [p5v1 →](../p5v1/)
