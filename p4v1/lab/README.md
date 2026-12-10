# Lab: how web APIs work

Create, read, update and close tickets in the lab help desk API, first with curl, then with Python.

```bash
# start the lab services: see lab-services/README.md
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
