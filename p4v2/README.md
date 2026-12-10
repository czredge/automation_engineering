# P4-V2 · API Authentication and OAuth 2.0

**Stage 4: APIs and Integration** · Lesson 41 of 88

> Get a token with the OAuth 2.0 client credentials flow, watch scopes refuse what a client isn't allowed to do, then watch a slow script die thirty seconds in when its token expires, and fix it.

## Goal

Compare API keys, OAuth 2.0 tokens and passwords, use the client credentials flow, read 401 and 403 correctly, limit clients with scopes, and renew tokens inside the client before they expire.

## Before you start

- **Builds on:** P4-V1 (requests and status codes), P3-V7 (keeping secrets)
- **Time:** about 2 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Authenticate to the lab API with client credentials and handle an expired token.**

Get a token with client credentials, and see what scopes allow and refuse. Run a slow job past the token's expiry, and watch it fail. Then put the renewal inside the client, so every script that uses it just works.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `helpdesk_client.py`, `README.md`, `slow_export.py`, `WORKSHEET.md`.

## Lab walkthrough

Build the three refusals on purpose and record each status code and error: a write with a read-only token (403), a request for a scope the client doesn't have (400 `invalid_scope`), and a wrong secret (401 `invalid_client`). Then run `slow_export.py` with and without the renewing client, and compare the times at which each fails or renews.

The client's "renew once on 401" path wasn't shown on screen: an attempt to revoke tokens by restarting the service produced connection errors instead, which are the subject of P4-V4. Test that path with a mocked API in P4-V8.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P4-V1](../p4v1/) · [All lessons](../README.md) · [P4-V3 →](../p4v3/)
