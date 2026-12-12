# P6-V7 · Stage 6 Project: Production-Ready Automation

Stage 6 · Operating Automation Safely · Lesson 63 of 88

*Take the access-request process and run it as if a real company depended on it: review every permission and prove the forbidden actions fail, answer audit questions in one query, alert on silence and failure, and ship a change with a record. The change broke production for real; the monitor caught it in 30 seconds and the rollback took 11.*

**Video:** this lesson's video is linked from chapter P6-V7 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Harden and operate the Stage 5 access-request process as if a real company depended on it.

## Before you start

**Builds on:** All of Stage 6, P5-V8 (the access-request process)

**Before you start:** Lab folder `p6v7`. Time: about 10–15 hours.

## Files

This folder holds:

- [`CHANGE-002.md`](CHANGE-002.md)
- [`Dockerfile`](Dockerfile)
- [`RUNBOOK.md`](RUNBOOK.md)
- [`access_mq.py`](access_mq.py)
- [`check_login.py`](check_login.py)
- [`compose.yaml`](compose.yaml)
- [`deploy-repo.bundle`](deploy-repo.bundle)
- [`permission_review.py`](permission_review.py)
- [`predeploy.sh`](predeploy.sh)
- [`prove.py`](prove.py)
- [`rules.yaml`](rules.yaml)
- [`who_granted.py`](who_granted.py)

## Steps

1. Review every identity the process uses, as it really is, not as documented: the broker, the directory, and the running containers. 
```
python permission_review.py
```
2. Prove least privilege: every forbidden action must be refused. `prove.py` counts only a 403 as a pass, so a broken test can't look like a passing one. 
```
python prove.py
```
3. Write the audit query someone will ask for, joined on the request id across the directory log and the access audit trail: 
```
python who_granted.py <user> <group>
```
4. Make both silence (no consumer) and failures (dead letters, failed runs) alert, with the monitor from P6-V5, and show each one firing and resolving.
5. Ship one real hardening change with a change record. Check each login against its queue before deploying (`predeploy.sh`), and time a rollback.
6. Hand in the permission review before and after, `prove.py` with 0 allowed, the audit query answered, both alerts firing and resolving, the change record, the rollback time, and a runbook someone else could follow.

## You're done when

- [ ] Least privilege is proven, not claimed: `prove.py` reports 0 forbidden actions allowed.
- [ ] Silence and failures both alert, and resolve.
- [ ] Your change can be rolled back in minutes, and you've timed it.
- [ ] Someone else could run the process from your runbook.

## If it doesn't work

- **A worker crash-loops after it gets its own broker login.** A passive queue check still needs configure permission. Declare nothing in the worker, and check each login against its queue with `predeploy.sh` first.
- **The audit query shows "(none recorded)".** That grant was made before the audit context existed. Say so in your answer: it can't be fully explained.

## About this kit

The stage 5 access-request process, run as if a real company depended on it.

| Deliverable | In this kit |
|---|---|
| Permission review | `permission_review.py` (reads what IS allowed: broker, directory, running containers) and `prove.py` (every forbidden action must be refused) |
| Audit queries | `who_granted.py <user> <group>`: one query across the directory log and the access audit trail, joined on the request id |
| Dashboards and alerts | the monitor from the monitoring lesson, `rules.yaml`: silence (no consumer) and failures (dead letters, failed runs) |
| Change record | `CHANGE-002.md`, including the failed first attempt |
| Rollback evidence | `deploy-repo.bundle` (`git clone deploy-repo.bundle deploy`): the change, its revert, and the second attempt |
| Runbook | `RUNBOOK.md` |

### Hand in

The same six things for your process, from real runs: review before and after, `prove.py` with 0 allowed, one audit query answered, both kinds of alert firing and resolving, a change record, and a rollback you timed.

**Judged on:** least privilege proven, not claimed; silence and failures both alert; a change can be rolled back in minutes; someone else could run it from your runbook.

### What happened in the video (real)

- The review found both workers on the broker's default login, allowed everything.
- CHANGE-002 gave them their own logins. The first deploy crash-looped: a passive queue check still needs configure permission. The monitor alerted in 30 seconds; the rollback took 11 seconds.
- Attempt 2 declares nothing, and `predeploy.sh` checks each login against its queue first.
- Grants made before the audit context existed can't be fully explained by the audit query: they show "(none recorded)".

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p6v6](../p6v6/) · [All lessons](../README.md) · [p7v1 →](../p7v1/)
