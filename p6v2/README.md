# P6-V2 · Token and Scope Hygiene

Stage 6 · Operating Automation Safely · Lesson 58 of 88

*A job that only creates tickets had a token that could read them all, and quietly copy every new ticket to someone else's server. Split the shared OAuth client into one per automation with the smallest scopes, hit invalid_scope on the way, then run a real leak drill: a secret and a token pasted into chat, found, revoked and rotated.*

**Video:** this lesson's video is linked from chapter P6-V2 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Reduce an integration to the minimum scopes, and revoke a leaked token in the lab.

## Before you start

**Builds on:** P4-V2 (OAuth and scopes), P6-V1 (one identity per automation)

**Before you start:** Lab folder `p6v2`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`debug_paste.py`](debug_paste.py)
- [`from_chat.py`](from_chat.py)
- [`hd-clients.py`](hd-clients.py)
- [`hd_inventory.py`](hd_inventory.py)
- [`larkfield.py`](larkfield.py)
- [`leak_scan.py`](leak_scan.py)
- [`listener.py`](listener.py)
- [`n8n_hd_creds.py`](n8n_hd_creds.py)
- [`new_ticket.py`](new_ticket.py)
- [`revoke_token.py`](revoke_token.py)
- [`scope_review.py`](scope_review.py)
- [`try_client.py`](try_client.py)
- [`what_can_it_do.py`](what_can_it_do.py)

## Steps

1. Start a stand-in for someone else's server, and see what an over-scoped token can do: 
```
python listener.py 9999 &
python what_can_it_do.py
```
2. List every help desk call in the code, and the scope each call needs: 
```
python hd_inventory.py
```
3. Give each automation its own client that asks for exactly those scopes, and prove it works and is refused the rest. Give n8n one credential per workflow, only for the help desk's domain. 
```
hd-clients create offboarding-assets tickets:create
python try_client.py            # it can create; it can't close (403)
python n8n_hd_creds.py
```
4. Retire the shared client, and show from the auth log that nothing used it after the switch.
5. Run the leak drill, and time it from the moment the paste appears to the moment both the token and the secret are refused: 
```
python debug_paste.py           # re-enacts a secret and a token pasted into chat
python leak_scan.py
python revoke_token.py <token>
hd-clients rotate offboarding-assets
```
6. Restart anything that read the old secret at startup, and update n8n's own copy. Then run the review, and write the drill into the runbook, with every place that holds a copy of the secret: 
```
python scope_review.py <since>
```

## You're done when

- [ ] Each automation has its own client, asks for only the scopes it uses, and is refused the rest.
- [ ] The auth log shows nothing used the shared client after the switch.
- [ ] The leaked token and secret both stop working, and you've timed the drill.

## If it doesn't work

- **A new, smaller client is refused with `invalid_scope`.** The client library asked for its default scopes. Make each caller name its client and its scopes.
- **The leaked secret still makes tokens after you revoked the token.** Revoking a token doesn't touch the secret. Rotate the secret too.
- **A job fails after the rotation.** It read the old secret at startup. Restart it; n8n keeps its own copy in its credential.

## About this kit

Every automation gets its own OAuth client, asks only for the scopes it uses, and a leaked token or secret is dealt with in minutes.
The lab help desk now has finer scopes (`tickets:read`, `tickets:create`, `tickets:update`, `webhooks:manage`), token revocation (`POST /oauth/revoke`), and an auth log of every token issued, used, refused or revoked. `hd-clients.py` is its admin tool.

```bash
python listener.py 9999 &          # a stand-in for someone else's server
python what_can_it_do.py           # a job that only creates tickets... can also read them all and add a webhook
python hd_inventory.py             # every help desk call in the code, and the scope it needs
hd-clients create offboarding-assets tickets:create     # one client per automation
python try_client.py               # it can create; it can't close (403)
python n8n_hd_creds.py             # one n8n credential per workflow, only for the help desk's domain
# the leak drill
python debug_paste.py              # re-enacts a secret and a token pasted into chat
python leak_scan.py                # finds them
python revoke_token.py <token>     # the token stops working at once
hd-clients rotate offboarding-assets    # the secret too, and every token made with it
python scope_review.py <since>     # allowed vs used vs refused, per client
```

### What went wrong in the video

- The shared client let the offboarding job register a webhook, so every new ticket also went to a server we didn't own.
- The client library asked for `tickets:read tickets:write` by default, so the new, smaller client was refused (`invalid_scope`). The library no longer has a default: each caller names its client and its scopes.
- Revoking the leaked token wasn't enough: the secret in the same message could make new tokens until it was rotated.
- Anything that read the old secret at startup (a running job) needs a restart after a rotation; n8n keeps its own copy in its credential.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p6v1](../p6v1/) · [All lessons](../README.md) · [p6v3 →](../p6v3/)
