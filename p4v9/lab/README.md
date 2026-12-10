# Stage project: connect ticketing to chat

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

## Hand in

- The code and tests, and the `pytest` output.
- The sequence diagram.
- Failure evidence: the worker's log with chat failing, a forged webhook rejected, a ticket created while the receiver was down and caught by reconcile, and `check.py` passing after running everything twice.
- Three sentences: what happens if the worker crashes after posting to chat but before linking the ticket, and why that's safe.

**Judged on:** no lost or duplicate messages; forged webhooks rejected; tests cover the failure paths. All names and data are fictional.
