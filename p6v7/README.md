# P6-V7 · Stage 6 Project: Production-Ready Automation

Stage 6 · Operating Automation Safely · lesson 63 of 88

*Take the access-request process and run it as if a real company depended on it: review every permission and prove the forbidden actions fail, answer audit questions in one query, alert on silence and failure, and ship a change with a record. The change broke production for real; the monitor caught it in 30 seconds and the rollback took 11.*

**Book:** *Automation Engineering*, chapter P6-V7. The chapter explains the lesson and links to its video.

## Goal

Review permissions as they really are, prove least privilege by attempting forbidden actions, ship a hardening change with a record, recover with a planned rollback, check for regressions end to end, answer an audit question in one query, and write a runbook.

## Before you start

- **Builds on:** All of Stage 6, P5-V8 (the access-request process).
- **Time:** about 10–15 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `prove.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your project

**Harden and operate the Stage 5 process as if a real company depended on it.**

Review every identity it uses, and prove the forbidden actions fail. Write the audit query someone will ask for. Make sure both silence and failure raise an alert, and show them firing and resolving. Then ship one real change with a record, and a rollback you have timed. Hand in the permission review, audit queries, dashboards, change record and rollback evidence, with a runbook.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
