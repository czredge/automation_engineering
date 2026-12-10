# P3-V8 · Stage 3 Project: Automate New-Hire Onboarding

Stage 3 · Automation Foundations · lesson 39 of 88

*Combine every part of the stage into one onboarding job: accounts and groups, a welcome email, a daily schedule and an HR-file trigger, an encrypted token, and a report. On the way, one bad department stops every welcome email, a fix sends everyone two, and the verify script passes a check that crashed.*

**Book:** *Automation Engineering*, chapter P3-V8. The chapter explains the lesson and links to its video.

## Goal

Build an onboarding automation end to end, validate input before acting, send each email exactly once with a ledger, let a final report decide success, and test your verification checks by making them fail.

## Before you start

- **Builds on:** All of Stage 3.
- **Time:** about 10–15 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your project

**Automate onboarding for a fictional company: accounts, groups, welcome email and a report, safe to rerun, with clear failures and no secrets in code or logs.**

Accounts, groups and exactly one welcome email per hire, every morning and whenever HR saves the file. Safe to rerun, clear when something fails, and no token in any file or log. Prove it with the verify script, including one check you have seen fail. Hand in the scripts, config, run logs, the runbook, and an honest before-and-after.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
