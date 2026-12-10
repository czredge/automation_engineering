# P6-V6 · Change Management and Rollback

**Stage 6: Operating Automation Safely** · Lesson 62 of 88

> Ship a real change to an approval workflow the careful way: Git, a reviewed diff, tests against a staging copy, a change record and a traceable deploy. Then a timed rollback drill finds what a drill should: the wrong command, tests that vanished with the revert, a leftover fault, and requests in flight that ignore the rollback.

## Goal

Put what's running into Git and check for drift, review a workflow change through its source, test on a staging copy that touches nothing, write a change record with the rollback first, deploy traceably, update every check that knows the process, and run a timed rollback drill.

## Before you start

- **Builds on:** P2-V3 (Git), P2-V8 (change records), P5-V7 (reviewing workflows), P5-V8 (the access workflow)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Ship a workflow change through review and testing, then roll it back cleanly.**

Get what's running into Git, and check that it matches. Make the change on a branch, review the source, and test it on a copy that touches nothing. Write the change record, deploy, and run every check you have, including the end-to-end one. Then roll it back, time it, and write down what the drill found. It will find something.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `access-request/`, `CHANGE-001.md`, `changes-repo.bundle`, `deploy.py`, `inflight.py`, `README.md`, `tests/`, `verify.py`, `WORKSHEET.md`.

## Lab walkthrough

The whole Git history is in the lab kit as a bundle you can clone. Reverting a merge needs `git revert -m 1 <merge>`, which says which parent to keep; practice it before you need it. The test requests left waiting for approval were rejected afterwards, so none of them granted access.

n8n's paid editions have their own environments and version history; the lesson uses Git and the public API so that it works anywhere.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P6-V5](../p6v5/) · [All lessons](../README.md) · [P6-V7 →](../p6v7/)
