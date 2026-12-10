# P6-V7 · Stage 6 Project: Production-Ready Automation

**Stage 6: Operating Automation Safely** · Lesson 63 of 88

> Take the access-request process and run it as if a real company depended on it: review every permission and prove the forbidden actions fail, answer audit questions in one query, alert on silence and failure, and ship a change with a record. The change broke production for real; the monitor caught it in 30 seconds and the rollback took 11.

## Goal

Review permissions as they really are, prove least privilege by attempting forbidden actions, ship a hardening change with a record, recover with a planned rollback, check for regressions end to end, answer an audit question in one query, and write a runbook.

## Before you start

- **Builds on:** All of Stage 6, P5-V8 (the access-request process)
- **Time:** about 10–15 hours
- Work inside your practice lab VM (P1-V4).

## Your project

**Harden and operate the Stage 5 process as if a real company depended on it.**

Review every identity it uses, and prove the forbidden actions fail. Write the audit query someone will ask for. Make sure both silence and failure raise an alert, and show them firing and resolving. Then ship one real change with a record, and a rollback you have timed. Hand in the permission review, audit queries, dashboards, change record and rollback evidence, with a runbook.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `access_mq.py`, `CHANGE-002.md`, `check_login.py`, `compose.yaml`, `deploy-repo.bundle`, `Dockerfile`, `permission_review.py`, `predeploy.sh`, `prove.py`, `README.md`, `rules.yaml`, `RUNBOOK.md`, `who_granted.py`.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P6-V6](../p6v6/) · [All lessons](../README.md) · [P7-V1 →](../p7v1/)
