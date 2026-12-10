# Lab: service accounts and least privilege

One account per automation, only the permissions it needs, written down and reviewed, and a sealed break-glass account.
The lab directory supports service accounts (`dir-accounts.py` is its admin tool); real directories and cloud platforms have the same idea under their own names.

```bash
python who.py tom.becker                  # who changed this account? (before: a token's last four characters)
python inventory.py                       # which credentials do our automations use, and who shares them
# 1. one account per automation, everything allowed for now
for a in svc-onboarding svc-n8n svc-provisioner svc-offboarding svc-groupcheck; do dir-accounts create $a "*"; done
#    point each automation at its own token (and n8n: python swap_credential.py), then run each one normally
python usage.py <since>                   # 2. what each account actually used
#    3. write permissions.yaml from the CODE (what it can do), checked against the log (what it did); then
python apply_perms.py
./smoke.sh <requester> <group> <leaver>   # 4. prove everything still works
#    5. retire the shared token; find and move anything still using it
python review.py <since>                  # 6. the review: unused, refused, break-glass use (emailed to it-ops)
```

| File | What it is |
|---|---|
| `who.py` | who changed what, from the directory's log |
| `inventory.py` | credentials used by each automation, found in the code, n8n's workflows and the broker |
| `usage.py` | permissions each account used, and was refused |
| `permissions.yaml`, `apply_perms.py` | the reviewed permissions, with reasons, and the script that applies them |
| `smoke.sh` | runs every automation once and says which still work |
| `review.py` | the periodic access review |
| `dir-accounts.py` | the lab directory's admin tool: create, set, disable, rotate |
| `swap_credential.py` | gives n8n its own directory credential |

Tokens are written to files with mode 600 outside the kit; only their hashes are stored by the directory. Never put a token in the code or in Git.

## What went wrong in the video

Permissions copied from a normal day's log missed `users:create`: nobody new had started that day. The first new hire failed with 403. The log shows what an automation did; the code shows what it can do. Use both.
