# Lab: integration patterns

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
