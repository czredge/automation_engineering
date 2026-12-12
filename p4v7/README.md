# P4-V7 · Integration Patterns

Stage 4 · Apis and Integration · Lesson 46 of 88

*Seven scripts connect five systems, two of them owned by nobody. Deliver the same six events to a failing chat system two ways: directly, which loses four, and through a queue, which retries three, sets one aside as a dead letter, and quietly changes the order.*

**Video:** this lesson's video is linked from chapter P4-V7 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Redraw a tangle of direct integrations as a hub with a queue, and explain the trade-offs.

## Before you start

**Builds on:** P4-V4 (retries and backoff), P4-V5 (events)

**Before you start:** Lab folder `p4v7`. Time: about 2 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`direct.py`](direct.py)
- [`enqueue.py`](enqueue.py)
- [`events.jsonl`](events.jsonl)
- [`integrations.yaml`](integrations.yaml)
- [`larkfield.py`](larkfield.py)
- [`queue_lib.py`](queue_lib.py)
- [`tangle.py`](tangle.py)
- [`worker.py`](worker.py)

## Steps

1. Map the tangle, and draw the "before" picture: one arrow per link, labeled with its owner, its trigger, and where its credential lives. Circle every link whose owner has left or is unknown. 
```
pip install pyyaml requests
python tangle.py
```
2. Redraw it as a hub: each system connects once, to an integration hub with a queue. Count the links and credentials now.
3. Make chat fail three times, and deliver the six events directly: 
```
curl -s -X POST localhost:8300/_lab/reset
curl -s -X POST localhost:8300/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 3, "status": 503}'
python direct.py
```
4. Reset, set the same failure, and deliver them through the queue: 
```
rm -f queue.db && python enqueue.py && python worker.py
```
5. Put the results side by side: delivered, lost, retried, dead. Look at the order of messages in `#it-ops`, and note what changed.
6. Write the trade-offs in a short table, direct versus hub and queue: speed, failure, ordering, cost, and who has to run it, and who watches the dead letters.

## You're done when

- [ ] Your before and after drawings show every link, with its owner.
- [ ] You've compared the two runs: what was lost directly, what the queue retried, and what went to dead letters, and why.
- [ ] Your trade-off table includes ordering, and who watches the dead letters.

## If it doesn't work

- **The second run behaves differently from the first.** The fault was used up. Reset chat and set the same fault before each run.
- **One event always goes to dead letters.** That's expected: it's addressed to a channel that doesn't exist, so retrying can't help.

## About this kit

Maps Larkfield's direct integrations (fictional), then compares calling a system directly with putting a queue in between, while the chat system is failing.

```bash
pip install pyyaml requests
python tangle.py                                    # how tangled is it?

# make chat fail 3 times (lab-only endpoint), then deliver the same six events two ways
curl -s -X POST localhost:8300/_lab/reset; curl -s -X POST localhost:8300/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 3, "status": 503}'
python direct.py
curl -s -X POST localhost:8300/_lab/reset; curl -s -X POST localhost:8300/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 3, "status": 503}'
rm -f queue.db && python enqueue.py && python worker.py
```

| File | What it is |
|---|---|
| `integrations.yaml` | the direct links found in scripts and scheduled tasks |
| `tangle.py` | counts links, credentials and owners |
| `events.jsonl` | six ticket events to deliver to chat (one to a channel that doesn't exist) |
| `direct.py` | point to point: call chat at once, lose the event if it fails |
| `queue_lib.py`, `enqueue.py`, `worker.py` | a tiny durable queue in SQLite, and a worker with retries, backoff and a dead-letter state |
| `WORKSHEET.md` | the task |

The SQLite queue is only to show the pattern; the workflow stage uses a real message broker. All names and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p4v6](../p4v6/) · [All lessons](../README.md) · [p4v8 →](../p4v8/)
