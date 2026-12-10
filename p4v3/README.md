# P4-V3 · Working with JSON and Schemas

**Stage 4: APIs and Integration** · Lesson 42 of 88

> Map a help desk ticket to a chat message. The first try crashes on the most important ticket and posts "Assigned to: None". Then JSON Schema checks both sides: it stops a 6,900-character message, catches a future version of the help desk, and quietly skips date checks until one package is installed.

## Goal

Map fields between two systems, including empty ones, write JSON Schemas for input and output, handle oversized values, reject unexpected input instead of crashing, and check that every validation rule actually runs.

## Before you start

- **Builds on:** P4-V1 (the help desk API), P2-V2 (JSON in Python)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Map a ticket from the help desk format to the chat format, and validate both with JSON Schema.**

Write the mapping table, including what happens when a field is empty. Then write a schema for each side. Feed it a long ticket and a ticket from a future version. Make sure every check can fail, then post, post again, and get one message.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `chat-message.schema.json`, `larkfield.py`, `map_ticket.py`, `map_v1.py`, `README.md`, `seed.py`, `ticket-after-upgrade.json`, `ticket.schema.json`, `WORKSHEET.md`.

## Lab walkthrough

A mapping table is the design document here: one row per output field, with its source field, the rule, and what to do when the source is empty or unexpected. Write it before the code.

To test that every rule runs, make a small set of bad inputs, one per rule (a missing required field, an unknown priority, a wrong date format, a message that is too long), and check that each is rejected with the reason you expect. `ticket-after-upgrade.json` is made up to show what a future version might send; the lab's help desk doesn't send it.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P4-V2](../p4v2/) · [All lessons](../README.md) · [P4-V4 →](../p4v4/)
