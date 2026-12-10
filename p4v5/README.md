# P4-V5 · Webhooks and Events

**Stage 4: APIs and Integration** · Lesson 44 of 88

> Build a webhook receiver for a help desk. The first one believes a forged "urgent" ticket sent with curl. Add an HMAC signature check, then stop replays of real deliveries, then find out what happens to events sent while the receiver is down, and why the obvious catch-up script misses them.

## Goal

Compare polling and webhooks, verify HMAC signatures over the raw body, reject old and repeated deliveries, and catch up on lost events from a checkpoint.

## Before you start

- **Builds on:** P4-V1 (the help desk API), P4-V4 (paging through tickets)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Receive ticket-created webhooks, verify their signatures, and reject a forged one.**

Forge an event at the naive receiver first, so you see the problem. Then verify the signature over the raw body. Reject deliveries that are old or already seen. Then stop the receiver, lose some events on purpose, and catch up from a checkpoint.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `larkfield.py`, `new_ticket.py`, `README.md`, `receiver.py`, `receiver_v1.py`, `receiver_v2.py`, `reconcile.py`, `register.py`, `replay.py`, `WORKSHEET.md`.

## Lab walkthrough

The receivers run with Uvicorn on port 8400, with Python 3.13. To send a forgery, copy a real delivery's body into a file and `curl` it with the `Content-Type` header and no signature, then with a signature you made up. To test replays, save a real delivery's headers and body, and send them again with `curl`.

The list of seen signatures only needs to remember each one for as long as the freshness window, five minutes here, so it stays small.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P4-V4](../p4v4/) · [All lessons](../README.md) · [P4-V6 →](../p4v6/)
