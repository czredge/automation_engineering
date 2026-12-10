# Lab: API authentication and OAuth 2.0

Get access tokens from the lab help desk with the OAuth 2.0 client credentials flow, see scopes at work, and survive token expiry.

```bash
# start the help desk with short-lived tokens, so you can watch them expire (see the lab services in the previous lab)
TOKEN_TTL=30 TICKETING_CLIENTS="$(cat ~/.lab/ticketing-clients.json)" ./venv/bin/uvicorn ticketing:app --port 8200 &
python3 slow_export.py        # gets one token, then fails after 30 s
python3 helpdesk_client.py    # renews the token before it expires
```

| File | What it is |
|---|---|
| `slow_export.py` | the first try: one token for the whole run |
| `helpdesk_client.py` | a small client that renews its token 10 s before expiry, and once more on a 401 |
| `WORKSHEET.md` | the task |

Client secrets live in `~/.lab/ticketing-clients.json` (mode 600), never in the scripts. These are examples for your practice lab: read them before you run them.
