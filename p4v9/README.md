# P4-V9 · Stage 4 Project: Connect Ticketing to Chat

**Stage 4: APIs and Integration** · Lesson 48 of 88

> Build the whole integration: signed webhooks in, a queue, a worker that posts to chat and links the message back to the ticket, and a reconcile job for anything missed. Then break it: chat fails three times, the receiver goes down, a forged webhook arrives. A check proves every urgent ticket reached chat exactly once.

## Goal

Design and build a complete integration, make a two-step worker safe to retry, test the failure paths first, break it for real, and prove with a check that nothing was lost or duplicated.

## Before you start

- **Builds on:** All of Stage 4
- **Time:** about 10–15 hours
- Work inside your practice lab VM (P1-V4).

## Your project

**When a high-priority ticket is created, post it to the team chat channel and write the chat link back to the ticket.**

Draw the design, then write the tests for the failure paths before going live. Break it for real: chat failing, the receiver down, a forged webhook. Then prove it, and run everything twice. Hand in the code, the tests, a sequence diagram and the failure-handling evidence.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `bridge.py`, `check.py`, `larkfield.py`, `new_ticket.py`, `pytest.ini`, `README.md`, `SEQUENCE.md`, `tests/`.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P4-V8](../p4v8/) · [All lessons](../README.md) · [P5-V1 →](../p5v1/)
