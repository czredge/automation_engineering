# P3-V8 · Stage 3 Project: Automate New-Hire Onboarding

**Stage 3: Automation Foundations** · Lesson 39 of 88

> Combine every part of the stage into one onboarding job: accounts and groups, a welcome email, a daily schedule and an HR-file trigger, an encrypted token, and a report. On the way, one bad department stops every welcome email, a fix sends everyone two, and the verify script passes a check that crashed.

## Goal

Build an onboarding automation end to end, validate input before acting, send each email exactly once with a ledger, let a final report decide success, and test your verification checks by making them fail.

## Before you start

- **Builds on:** All of Stage 3
- **Time:** about 10–15 hours
- Work inside your practice lab VM (P1-V4).

## Your project

**Automate onboarding for a fictional company: accounts, groups, welcome email and a report, safe to rerun, with clear failures and no secrets in code or logs.**

Accounts, groups and exactly one welcome email per hire, every morning and whenever HR saves the file. Safe to rerun, clear when something fails, and no token in any file or log. Prove it with the verify script, including one check you have seen fail. Hand in the scripts, config, run logs, the runbook, and an honest before-and-after.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `check_accounts.py`, `new-hires.csv`, `onboarding-hr.path`, `onboarding.first-try.service`, `onboarding.service`, `onboarding.timer`, `README.md`, `report.py`, `roles.psd1`, `RUNBOOK.md`, `Sync-LabUsers.ps1`, `TIME-ESTIMATE.md`, `verify-onboarding.sh`, `welcome.py`, `welcome.txt.j2`.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P3-V7](../p3v7/) · [All lessons](../README.md) · [P4-V1 →](../p4v1/)
