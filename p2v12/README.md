# P2-V12 · Verifying AI Outputs

Stage 2 · Automation and AI · lesson 24 of 88

*AI answers sound right even when they're wrong. Catch an inaccurate explanation that nearly went into this course, and correct it with evidence.*

**Book:** *Automation Engineering*, chapter P2-V12. The chapter explains the lesson and links to its video.

## Goal

Recognize how AI explanations go wrong, split an answer into checkable claims, check them against primary sources and safe lab tests, write a corrected explanation, and treat AI-suggested commands and packages with care.

## Before you start

- **Builds on:** P2-V11 (the cron failure), P1-V11 (verify with evidence).
- **Time:** about 1.5 hours.
- **Needs:** includes `verification-checklist.md`.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `verification-checklist.md`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Identify and correct an inaccurate explanation.**

Ask an AI assistant to explain something in your lab, such as why a command behaves differently under cron or `sudo`. Split the answer into checkable claims, and check each one against documentation or a safe test in your lab.

Mark each claim as confirmed, false or unverified, with the evidence. Then write the corrected explanation. If every claim checks out, try another question until you find one that doesn't.

## Lab walkthrough

Every terminal in the lesson is real output from Ubuntu 24.04 with cron `3.0pl1-184ubuntu2`. The commands: `strings /usr/sbin/cron | grep '^/usr/bin:'` (cron's built-in PATH; the crontab man page doesn't document this value, so the program itself is the primary source), `dpkg -S /bin/ip`, `ls -ld /bin`, and `env -i PATH=/usr/bin:/bin /bin/sh -c 'command -v ip; echo "exit=$?"'`. `verification-checklist.md` holds the claim log from the lesson, filled in, as a model for yours.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
