# P3-V8 · Stage 3 Project: Automate New-Hire Onboarding

Stage 3 · Automation Foundations · Lesson 39 of 88

*Combine every part of the stage into one onboarding job: accounts and groups, a welcome email, a daily schedule and an HR-file trigger, an encrypted token, and a report. On the way, one bad department stops every welcome email, a fix sends everyone two, and the verify script passes a check that crashed.*

**Video:** this lesson's video is linked from chapter P3-V8 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Automate onboarding for a fictional company: accounts, groups, a welcome email, and a report, safe to rerun, with clear failures and no secrets in code or logs.

## Before you start

**Builds on:** All of Stage 3

**Before you start:** Lab folder `p3v8`. Time: about 10–15 hours.

## Files

This folder holds:

- [`RUNBOOK.md`](RUNBOOK.md)
- [`Sync-LabUsers.ps1`](Sync-LabUsers.ps1)
- [`TIME-ESTIMATE.md`](TIME-ESTIMATE.md)
- [`check_accounts.py`](check_accounts.py)
- [`new-hires.csv`](new-hires.csv)
- [`onboarding-hr.path`](onboarding-hr.path)
- [`onboarding.first-try.service`](onboarding.first-try.service)
- [`onboarding.service`](onboarding.service)
- [`onboarding.timer`](onboarding.timer)
- [`report.py`](report.py)
- [`roles.psd1`](roles.psd1)
- [`verify-onboarding.sh`](verify-onboarding.sh)
- [`welcome.py`](welcome.py)
- [`welcome.txt.j2`](welcome.txt.j2)

## Steps

1. Put this stage together: the idempotent account sync with retries (P3-V6), one welcome email per hire through Mailpit (P3-V4), a report that decides the result, a daily timer at 06:30 and an HR-file trigger (P3-V5), and the encrypted token (P3-V7).
2. Check the input before acting: an unknown department must fail clearly, before any account is created.
3. Make the welcome email go out exactly once per hire, and only when the account and all its groups are ready. The kit's ledger does this.
4. Let the report decide: one line per hire, and exit 1 unless everyone is fully onboarded.
5. Prove it with `verify-onboarding.sh`: accounts and groups, one welcome each, a rerun that changes and sends nothing, the schedule and trigger, and no token leaks. Make one check fail on purpose, and keep its output.
6. Hand in the scripts, settings, run logs (the journal), the runbook, the verify output, and an honest before-and-after estimate, using `TIME-ESTIMATE.md`.

## You're done when

- [ ] An unknown department fails before any account is created.
- [ ] A second run changes nothing and sends nothing, and every hire has exactly one welcome email.
- [ ] `verify-onboarding.sh` passes, and you've seen at least one of its checks fail.
- [ ] No token appears in any file or log.

## If it doesn't work

- **Every hire got two welcome emails.** The job carried on after a failure and the email step ran twice. Send only from the ledger, once per hire.
- **A verify check passes even though it crashed.** A crashed check must count as a failure. Check each command's exit code, not just its output.
- **The verify script finds the token in its own processes.** Pass the token to the checks through standard input or a file, not the environment.

## About this kit

Everything from this stage, together: an idempotent account sync with retries (PowerShell), one welcome email per hire (Python, Jinja2, a test mail server), a report that decides the result, a daily timer and an HR-file trigger (systemd), and an encrypted token that never appears in files or logs.

| File | What it is |
|---|---|
| `Sync-LabUsers.ps1` | accounts and groups: checks the department first, looks before acting, retries temporary errors |
| `welcome.py`, `welcome.txt.j2` | welcome emails, once the account and all groups are ready; a ledger makes sure each hire gets exactly one |
| `report.py` | one line per hire; exit 1 unless everyone is fully onboarded |
| `onboarding.service`, `.timer`, `onboarding-hr.path` | the job, daily at 06:30, and when HR saves the file |
| `onboarding.first-try.service` | the first version (the sync's failure stopped every welcome email) |
| `verify-onboarding.sh`, `check_accounts.py` | proves it: accounts and groups, one welcome each, a rerun that changes and sends nothing, schedule and trigger, no token leaks |
| `RUNBOOK.md`, `TIME-ESTIMATE.md` | for whoever runs it next, and for whoever approved it |
| `new-hires.csv`, `roles.psd1` | fictional HR file and roles |

Deliverables: scripts, settings, run logs (the journal), the before-and-after estimate, the runbook, and the verify output. These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p3v7](../p3v7/) · [All lessons](../README.md) · [p4v1 →](../p4v1/)
