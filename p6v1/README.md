# P6-V1 · Service Accounts and Least Privilege

Stage 6 · Operating Automation Safely · lesson 57 of 88

*Five automations shared one all-powerful token, so the directory's log couldn't say who disabled an account. Split it into one service account each, cut the permissions down, break onboarding by trusting the log too much, fix it from the code, retire the shared token and seal a break-glass account.*

**Book:** *Automation Engineering*, chapter P6-V1. The chapter explains the lesson and links to its video.

## Goal

Inventory where a credential is used, give each automation its own service account, observe what each one uses, write permissions from the code with a reason for each, retire a shared credential, set up break-glass access, and review permissions on a schedule.

## Before you start

- **Builds on:** P1-V8 (service accounts), P3-V7 (secrets), all the Stage 3–5 automations.
- **Time:** about 3–4 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `dir-accounts.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**List every permission your automations use, remove the ones they don't need, and prove they still work.**

Start with an inventory, give each automation its own account, and watch what it uses. Write the permissions from the code, with a reason for each, and check them against the log. Then run a smoke test, including a path that doesn't run every day. Retire the shared credential, and do the broker too.

## Lab walkthrough

The full log is in `runs.log`. The lab directory gained service accounts for this lesson (`dir-accounts.py`), and stores only a hash of each token. For the broker, the same steps apply: one RabbitMQ user per automation, with permissions limited to the exchanges and queues it uses, as in P5-V8, then remove `guest`.

Make the smoke test use test accounts made for it. The lesson's smoke test offboarded a real (fictional) person, which is how Jose ended up needing break-glass.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
