# P4-V1 · How Web APIs Work

Stage 4 · Apis and Integration · Lesson 40 of 88

*Work a help desk's API by hand: read its documentation, then create, update and close a ticket, first with curl and then in Python. The first request fails with a 422, because of one missing header.*

**Video:** this lesson's video is linked from chapter P4-V1 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Use `curl` and Python to create, read, update, and close tickets in the lab's help desk API.

## Before you start

**Builds on:** P1-V9 (HTTP requests and responses), P2-V2 (Python, JSON and APIs)

**Before you start:** Lab folder `p4v1`, with the lab's help desk service running. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`get-token.sh`](get-token.sh)
- [`lab-services/README.md`](lab-services/README.md)
- [`lab-services/chat.py`](lab-services/chat.py)
- [`lab-services/ticketing.py`](lab-services/ticketing.py)
- [`tickets.py`](tickets.py)

## Steps

1. Start the lab services, and get a token. How the token is issued is the next lesson. 
```
TOKEN=$(./get-token.sh)
```
2. Open the API docs (`localhost:8200/docs`, or `/openapi.json`). List every path and method, and find the one that closes a ticket, before you send anything else.
3. Create a ticket with `curl`, leaving out the `Content-Type` header. Note the status code and message. Then create, read, update, and close one properly, and note each step's status code: 
```
curl -i -X POST localhost:8200/tickets -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
     -d '{"title": "Printer on floor 2 jams", "requester": "dana.cole", "priority": "normal"}'
curl -s localhost:8200/tickets/1 -H "Authorization: Bearer $TOKEN"
curl -s -X PATCH localhost:8200/tickets/1 -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" -d '{"status": "closed"}'
```
4. Make the API return 401, 404, 405, and 422 on purpose. For each, record the request, the status code and message, and whose mistake it was, with what you'd do next: fix the request, or retry later.
5. Do it all again in Python, and see what `raise_for_status()` does with the 404: 
```
python3 tickets.py
```

## You're done when

- [ ] You've created, read, updated, and closed a ticket with `curl`, and recorded each status code.
- [ ] You've caused 401, 404, 405, and 422, and said whose mistake each one was.
- [ ] The Python script stops on the first error instead of carrying on.

## If it doesn't work

- **Your first `POST` returns 422.** Check the `Content-Type: application/json` header before you check the JSON. Without it, `curl -d` sends form data. This is the mistake in the lesson's run.
- **Your ticket ids differ from the video's.** Your help desk already has tickets. The status codes and the shape of each response should still match.

## About this kit

Create, read, update and close tickets in the lab help desk API, first with curl, then with Python.

```bash
# start the lab services: see lab-services/README.md (or use P1-V4's Compose lab)
TOKEN=$(./get-token.sh)
curl -i -X POST localhost:8200/tickets -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
     -d '{"title": "Printer on floor 2 jams", "requester": "dana.cole", "priority": "normal"}'
curl -s localhost:8200/tickets/1 -H "Authorization: Bearer $TOKEN"
curl -s -X PATCH localhost:8200/tickets/1 -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"status": "closed"}'
python3 tickets.py
```

| File | What it is |
|---|---|
| `get-token.sh` | gets an access token (next lesson explains it) |
| `tickets.py` | create, read, update and close with `requests`, then a 404 on purpose |
| `lab-services/` | the fictional help desk and chat services |
| `WORKSHEET.md` | the task |

These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p3v8](../p3v8/) · [All lessons](../README.md) · [p4v2 →](../p4v2/)
