# P6-V3 · Audit Logs for Automations

**Stage 6: Operating Automation Safely** · Lesson 59 of 88

> The directory's log knew which automation changed an account, but not who asked or why, so a smoke test looked exactly like a real leaver. Make every automation pass on who it's acting for and the request behind it, record before and after, catch the ones that don't, and keep the log for as long as it's needed.

## Goal

Record the five things every change needs (who, for whom, why, what and when), pass a request id through every system, write structured audit lines, check coverage with a query, make sure what runs is what you changed, and set a retention policy with a verified archive.

## Before you start

- **Builds on:** P6-V1 (one account per automation), P5-V8 (the audit trail), P5-V6 (events)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Add structured audit logs to every action, and answer "who changed this account?" in one query.**

First, try the question with the logs you have today, and time it. Then make every automation send who it is acting for, and why. Check coverage with a query, and make sure what's running is what you changed. Finally, answer the question in one query, and write down how long you'll keep the log.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `audit_archive.py`, `auditlog.py`, `coverage.py`, `dir_client.py`, `directory_service.py`, `job_account.py`, `job_groups.py`, `publish_left.py`, `README.md`, `Sync-LabUsers.ps1`, `who_changed.py`, `WORKSHEET.md`.

## Lab walkthrough

Jose's and Lotte's accounts were really affected by the P6-V1 smoke test; the fixes shown are the real fixes. The archive cut-off was one day, so that there would be something to archive; a real policy is months.

A useful coverage query counts changes per account where "for whom" or the request id is empty, over the last day. Run it after every change to an automation, and expect zero.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P6-V2](../p6v2/) · [All lessons](../README.md) · [P6-V4 →](../p6v4/)
