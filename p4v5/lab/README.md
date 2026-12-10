# Lab: webhooks and events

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
