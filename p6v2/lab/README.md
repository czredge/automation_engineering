# Lab: token and scope hygiene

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

## What went wrong in the video

- The shared client let the offboarding job register a webhook, so every new ticket also went to a server we didn't own.
- The client library asked for `tickets:read tickets:write` by default, so the new, smaller client was refused (`invalid_scope`). The library no longer has a default: each caller names its client and its scopes.
- Revoking the leaked token wasn't enough: the secret in the same message could make new tokens until it was rotated.
- Anything that read the old secret at startup (a running job) needs a restart after a rotation; n8n keeps its own copy in its credential.
