# P6-V1 · Service Accounts and Least Privilege

Stage 6 · Operating Automation Safely · Lesson 57 of 88

*Five automations shared one all-powerful token, so the directory's log couldn't say who disabled an account. Split it into one service account each, cut the permissions down, break onboarding by trusting the log too much, fix it from the code, retire the shared token and seal a break-glass account.*

**Video:** this lesson's video is linked from chapter P6-V1 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

List every permission your automations use, remove the ones they don't need, and prove they still work.

## Before you start

**Builds on:** P1-V8 (service accounts), P3-V7 (secrets), all the Stage 3–5 automations

**Before you start:** Lab folder `p6v1`. Time: about 3–4 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`apply_perms.py`](apply_perms.py)
- [`dir-accounts.py`](dir-accounts.py)
- [`inventory.py`](inventory.py)
- [`permissions.yaml`](permissions.yaml)
- [`review.py`](review.py)
- [`smoke.sh`](smoke.sh)
- [`swap_credential.py`](swap_credential.py)
- [`usage.py`](usage.py)
- [`who.py`](who.py)

## Steps

1. Try to tell who changed an account today, then run the inventory, and note which credentials more than one automation shares: 
```
python who.py tom.becker
python inventory.py
```
2. Give each automation its own account, with everything allowed for now. Point each automation at its own token (for n8n, `python swap_credential.py`), and run each one the way it normally runs. 
```
for a in svc-onboarding svc-n8n svc-provisioner svc-offboarding svc-groupcheck; do dir-accounts create $a "*"; done
```
3. See what each account actually used, and was refused: 
```
python usage.py <since>
```
4. Write `permissions.yaml` from the code (what each automation can do), checked against the log (what it did), with a reason for every permission. Apply it. 
```
python apply_perms.py
```
5. Prove everything still works, with test accounts made for the smoke test. Include a path that doesn't run every day, such as a new hire or a rare group. 
```
./smoke.sh <requester> <group> <leaver>
```
6. Retire the shared token, and show that nothing still uses it. Do the broker too: one RabbitMQ user per automation, limited to its exchanges and queues, then remove `guest`.
7. Seal a break-glass account, use it once, run the review, and rotate the account afterwards: 
```
python review.py <since>
```

## You're done when

- [ ] Every automation has its own account, and every permission in `permissions.yaml` has a reason.
- [ ] The smoke test passes, including a path that doesn't run every day.
- [ ] The shared token and the broker's `guest` login are retired.
- [ ] The review reports the break-glass use.

## If it doesn't work

- **The first new hire fails with 403.** Permissions copied from one day's log miss what didn't happen that day, such as `users:create`. Write permissions from the code, and check them against the log.
- **The smoke test disabled a real person.** It ran offboarding on someone who isn't a test account. Use accounts made for the test; re-enable the person with break-glass, and record it.

## About this kit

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

### What went wrong in the video

Permissions copied from a normal day's log missed `users:create`: nobody new had started that day. The first new hire failed with 403. The log shows what an automation did; the code shows what it can do. Use both.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p5v8](../p5v8/) · [All lessons](../README.md) · [p6v2 →](../p6v2/)
