# P3-V6 · Errors, Retries and Idempotency

**Stage 3: Automation Foundations** · Lesson 37 of 88

> An outage halfway through leaves a new hire with an account but no groups, and rerunning the script can't fix it. Rewrite it to look before it acts, add only what's missing, and retry only the errors that can go away on their own.

## Goal

Tell bad input, permanent errors, temporary errors and partial failures apart, make a script idempotent by comparing desired and actual state, retry temporary errors with backoff and jitter, and recover from an outage by simply running again.

## Before you start

- **Builds on:** P3-V2 (the account script), P2-V6 (idempotency)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Make the account script safe to run twice, and recover cleanly from a failure halfway through.**

Break the old script halfway with the fault switch, and see what is left behind. Then rewrite it to look first and add only what's missing. Retry only the errors that can go away, with backoff. Then prove it: fail it halfway, rerun to finish, and rerun once more to see nothing change.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `new-hires.csv`, `New-LabUsers.ps1`, `README.md`, `roles.psd1`, `Sync-LabUsers.ps1`, `WORKSHEET.md`.

## Lab walkthrough

The fault switch's README says how to set "allow N writes, then fail M". Placing the fault after the fifth write is what leaves Tom half-finished; the lesson's first attempt placed it after the seventh write, which failed whole users instead, and is also in the log.

Good evidence is three runs side by side: the failed run with its exit code 1, the recovery run listing Tom as "fixed", and the final run with every hire "unchanged" and exit code 0.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P3-V5](../p3v5/) · [All lessons](../README.md) · [P3-V7 →](../p3v7/)
