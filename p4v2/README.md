# P4-V2 · API Authentication and OAuth 2.0

Stage 4 · Apis and Integration · Lesson 41 of 88

*Get a token with the OAuth 2.0 client credentials flow, watch scopes refuse what a client isn't allowed to do, then watch a slow script die thirty seconds in when its token expires, and fix it.*

**Video:** this lesson's video is linked from chapter P4-V2 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Authenticate to the lab API with client credentials, and handle an expired token.

## Before you start

**Builds on:** P4-V1 (requests and status codes), P3-V7 (keeping secrets)

**Before you start:** Lab folder `p4v2`. Time: about 2 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`helpdesk_client.py`](helpdesk_client.py)
- [`slow_export.py`](slow_export.py)

## Steps

1. Start the help desk with 30-second tokens, so you can watch them expire (the lab services are in P4-V1's folder): 
```
TOKEN_TTL=30 TICKETING_CLIENTS="$(cat ~/.lab/ticketing-clients.json)" ./venv/bin/uvicorn ticketing:app --port 8200 &
```
2. Request a token for `report-bot` with `curl`. Note what's in the response, how long it's valid, and its scope.
3. Cause three refusals on purpose, and record each status code and error: a write with the read-only token (403), a request for a scope the client doesn't have (400 `invalid_scope`), and a wrong secret (401 `invalid_client`).
4. Run `slow_export.py`, and note on which ticket it fails, and why there. Then run the renewing client, and note when it gets a new token: 
```
python3 slow_export.py
python3 helpdesk_client.py
```
5. Compare an API key, an OAuth bearer token, and a password: which can expire on its own, which can be limited by scope, and which you'd rather lose.

## You're done when

- [ ] You've recorded 403, 400 `invalid_scope`, and 401 `invalid_client`, and what each one means.
- [ ] `slow_export.py` failed at about 30 seconds, and `helpdesk_client.py` renewed its token before expiry and finished.

## If it doesn't work

- **The job fails with 401 partway through.** It used one token for the whole run. Renew inside the client, before expiry, as `helpdesk_client.py` does.
- **You want to test the client's "renew once on 401" path.** Restarting the service doesn't revoke tokens; it gives connection errors (P4-V4). Test that path with a mocked API in P4-V8.

## About this kit

Get access tokens from the lab help desk with the OAuth 2.0 client credentials flow, see scopes at work, and survive token expiry.

```bash
# start the help desk with short-lived tokens, so you can watch them expire (the lab services are in P4-V1's folder)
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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p4v1](../p4v1/) · [All lessons](../README.md) · [p4v3 →](../p4v3/)
