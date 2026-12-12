# P4-V5 · Webhooks and Events

Stage 4 · Apis and Integration · Lesson 44 of 88

*Build a webhook receiver for a help desk. The first one believes a forged "urgent" ticket sent with curl. Add an HMAC signature check, then stop replays of real deliveries, then find out what happens to events sent while the receiver is down, and why the obvious catch-up script misses them.*

**Video:** this lesson's video is linked from chapter P4-V5 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Receive ticket-created webhooks, verify their signatures, and reject a forged one.

## Before you start

**Builds on:** P4-V1 (the help desk API), P4-V4 (paging through tickets)

**Before you start:** Lab folder `p4v5`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`larkfield.py`](larkfield.py)
- [`new_ticket.py`](new_ticket.py)
- [`receiver.py`](receiver.py)
- [`receiver_v1.py`](receiver_v1.py)
- [`receiver_v2.py`](receiver_v2.py)
- [`reconcile.py`](reconcile.py)
- [`register.py`](register.py)
- [`replay.py`](replay.py)

## Steps

1. Start the naive receiver, register it, and create a ticket: 
```
pip install fastapi uvicorn requests
uvicorn receiver_v1:app --port 8400 &
python register.py http://localhost:8400/hooks/tickets     # creates webhook-secret (mode 600)
python new_ticket.py 'Forklift tablet will not sync' high
```
2. Send it a forged event, and note what a real automation would have done with it: 
```
curl -s -X POST localhost:8400/hooks/tickets -H 'Content-Type: application/json' \
  -d '{"event": "ticket.created", "ticket": {"id": 9999, "priority": "urgent", "title": "a forged ticket"}}'
```
3. Switch to `receiver_v2`, which checks the signature over the raw body. Send the forgery again, then a changed delivery (`python replay.py tamper`), then a real one unchanged (`python replay.py`). Note why the unchanged replay is accepted.
4. Switch to `receiver`, which also checks freshness (five minutes) and accepts each delivery once. Replay now, and again after five minutes, and note which check stopped each one.
5. Stop the receiver, create two tickets, start it, and create one more. Then catch up from the checkpoint: 
```
python reconcile.py
```
6. Write down what happens if the webhook secret leaks, and how you'd rotate it without losing events.

## You're done when

- [ ] The final receiver rejects the forgery, the changed delivery, and both replays.
- [ ] `reconcile.py` added both tickets created while the receiver was stopped.
- [ ] You can explain why the signature is checked over the raw bytes, not the parsed JSON.

## If it doesn't work

- **A replayed real delivery is accepted.** A valid signature only proves who sent it, not when. Check the timestamp's age, and remember each signature for the freshness window.
- **Reconcile misses the lost tickets.** It started from the newest event. Start from the last checkpoint you processed, as `reconcile.py` does.

## About this kit

Receives "ticket created" webhooks from the lab help desk, checks that each one is genuine, fresh and new, and catches up on any that were lost.

```bash
pip install fastapi uvicorn requests
uvicorn receiver_v1:app --port 8400 &                     # then, in another terminal:
python register.py http://localhost:8400/hooks/tickets    # creates webhook-secret (mode 600) and registers it
python new_ticket.py 'Forklift tablet will not sync' high
curl -s -X POST localhost:8400/hooks/tickets -H 'Content-Type: application/json' \
  -d '{"event": "ticket.created", "ticket": {"id": 9999, "priority": "urgent", "title": "a forged ticket"}}'

# stop v1, start receiver_v2 (signature) and then receiver (signature, freshness, no replays)
python replay.py tamper; python replay.py; python replay.py
python reconcile.py                                        # after stopping the receiver and creating tickets
```

| File | What it is |
|---|---|
| `receiver_v1.py` | believes anything |
| `receiver_v2.py` | checks the HMAC signature over the raw body |
| `receiver.py` | signature, 5-minute freshness, each delivery once, writes events.jsonl, answers 202 at once |
| `replay.py` | sends the last captured delivery again, as is or changed |
| `reconcile.py` | polls the API from a checkpoint and adds missed events |
| `register.py`, `new_ticket.py`, `larkfield.py` | helpers |
| `WORKSHEET.md` | the task |

The help desk signs `"<X-Timestamp>.<raw body>"` with HMAC-SHA256 and sends `X-Signature: sha256=<hex>`. It doesn't retry failed deliveries. All names and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p4v4](../p4v4/) · [All lessons](../README.md) · [p4v6 →](../p4v6/)
