# Runbook: access requests

**What it is:** people request access in a form; their manager approves by email (n8n workflow "Access request"); a signed approval goes to `access.provision`; the provisioner grants it and emails them; every step goes to `access.audit`, written by the auditor to an append-only database.

| Alert | What it means | First steps |
|---|---|---|
| nobody is consuming access.provision / access.audit | a worker is down | `cd deploy && docker compose ps && docker compose logs --tail 20 <service>`; recent deploy? roll it back (below) |
| new message(s) in access.dead | an approval was refused (bad signature, disabled account) or failed 5 times | `python audit.py <request id>`; a forged approval is a security event: tell security |
| n8n workflow 'Access request': failed run(s) | something broke that isn't a normal refusal (e.g. the directory is down) | open the run in n8n; `python verify.py` |

**Roll back a deploy:** `cd deploy && git revert -m 1 --no-edit HEAD && docker compose up -d`, then wait for `(healthy)`. Last time: 11 seconds.
**Before any deploy:** `./predeploy.sh` (each worker's login reaches its queue), then `prove.py` and `verify.py` after.
**Who granted what:** `python who_granted.py <user> <group>`.
