# P4-V7 · Integration Patterns

**Stage 4: APIs and Integration** · Lesson 46 of 88

> Seven scripts connect five systems, two of them owned by nobody. Deliver the same six events to a failing chat system two ways: directly, which loses four, and through a queue, which retries three, sets one aside as a dead letter, and quietly changes the order.

## Goal

Map existing integrations, compare point-to-point links with a hub, choose synchronous or asynchronous delivery, use a durable queue with retries and dead letters, and handle the ordering a queue changes.

## Before you start

- **Builds on:** P4-V4 (retries and backoff), P4-V5 (events)
- **Time:** about 2 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Redraw a tangle of five direct integrations as a hub with a queue, and explain the trade-offs.**

Map every direct link with its owner, and redraw it as a hub with a queue. Then make the target fail, and compare direct delivery with the queue. Write down the trade-offs, including order, and who will watch the dead letters.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `direct.py`, `enqueue.py`, `events.jsonl`, `integrations.yaml`, `larkfield.py`, `queue_lib.py`, `README.md`, `tangle.py`, `worker.py`, `WORKSHEET.md`.

## Lab walkthrough

The lesson used Python 3.13. Draw the "before" map with one arrow per link, labeled with its owner, its trigger and where its credential lives; unknown owners are findings in themselves. For the comparison, run `direct.py` and the queued version against the same chat failure and put the results side by side: delivered, lost, retried, dead.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P4-V6](../p4v6/) · [All lessons](../README.md) · [P4-V8 →](../p4v8/)
