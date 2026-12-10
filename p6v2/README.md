# P6-V2 · Token and Scope Hygiene

**Stage 6: Operating Automation Safely** · Lesson 58 of 88

> A job that only creates tickets had a token that could read them all, and quietly copy every new ticket to someone else's server. Split the shared OAuth client into one per automation with the smallest scopes, hit invalid_scope on the way, then run a real leak drill: a secret and a token pasted into chat, found, revoked and rotated.

## Goal

See what an over-scoped token can do, derive scopes from the calls each automation makes, give each automation its own OAuth client, bind credentials to their destination, run a leak drill (find, revoke, rotate), and understand token lifetimes and refresh tokens.

## Before you start

- **Builds on:** P4-V2 (OAuth and scopes), P6-V1 (one identity per automation)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Reduce an integration to the minimum scopes and revoke a leaked token in the lab.**

List every call and the scope it needs. Give each automation its own client, asking only for that. Prove each one still works and is refused the rest. Then retire the shared client. Finally, run the leak drill: find it, revoke the token, rotate the secret, and time how long it took.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `debug_paste.py`, `from_chat.py`, `hd-clients.py`, `hd_inventory.py`, `larkfield.py`, `leak_scan.py`, `listener.py`, `n8n_hd_creds.py`, `new_ticket.py`, `README.md`, `revoke_token.py`, `scope_review.py`, `try_client.py`, `what_can_it_do.py`, `WORKSHEET.md`.

## Lab walkthrough

For this lesson, the lab help desk gained finer scopes, a `POST /oauth/revoke` endpoint and an auth log; `hd-clients.py` is its admin tool. The leak was re-enacted on purpose with `debug_paste.py`, using a real secret and token, which were then revoked and rotated, and the test tickets were closed afterwards.

Time the drill from the moment the paste appears to the moment both the token and the secret are refused. Then write the steps into the runbook, including every place that holds a copy of the secret.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P6-V1](../p6v1/) · [All lessons](../README.md) · [P6-V3 →](../p6v3/)
