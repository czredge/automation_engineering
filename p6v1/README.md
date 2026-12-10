# P6-V1 · Service Accounts and Least Privilege

**Stage 6: Operating Automation Safely** · Lesson 57 of 88

> Five automations shared one all-powerful token, so the directory's log couldn't say who disabled an account. Split it into one service account each, cut the permissions down, break onboarding by trusting the log too much, fix it from the code, retire the shared token and seal a break-glass account.

## Goal

Inventory where a credential is used, give each automation its own service account, observe what each one uses, write permissions from the code with a reason for each, retire a shared credential, set up break-glass access, and review permissions on a schedule.

## Before you start

- **Builds on:** P1-V8 (service accounts), P3-V7 (secrets), all the Stage 3–5 automations
- **Time:** about 3–4 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**List every permission your automations use, remove the ones they don't need, and prove they still work.**

Start with an inventory, give each automation its own account, and watch what it uses. Write the permissions from the code, with a reason for each, and check them against the log. Then run a smoke test, including a path that doesn't run every day. Retire the shared credential, and do the broker too.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `apply_perms.py`, `dir-accounts.py`, `inventory.py`, `permissions.yaml`, `README.md`, `review.py`, `smoke.sh`, `swap_credential.py`, `usage.py`, `who.py`, `WORKSHEET.md`.

## Lab walkthrough

The lab directory gained service accounts for this lesson (`dir-accounts.py`), and stores only a hash of each token. For the broker, the same steps apply: one RabbitMQ user per automation, with permissions limited to the exchanges and queues it uses, as in P5-V8, then remove `guest`.

Make the smoke test use test accounts made for it. The lesson's smoke test offboarded a real (fictional) person, which is how Jose ended up needing break-glass.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P5-V8](../p5v8/) · [All lessons](../README.md) · [P6-V2 →](../p6v2/)
