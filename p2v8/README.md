# P2-V8 · Technical Communication

Stage 2 · Automation and AI · lesson 20 of 88

*The best fix is useless if nobody can repeat it. Write tickets, change records and runbooks with implementation, verification and rollback steps that people will actually follow.*

**Book:** *Automation Engineering*, chapter P2-V8. The chapter explains the lesson and links to its video.

## Goal

Write for the reader under pressure: useful tickets, change records, runbooks with checks and rollback, clear diagrams and handovers, and records that work as evidence.

## Before you start

- **Builds on:** P2-V3 (reviews), P2-V4 (the `lab-web` container).
- **Time:** about 2–3 hours.
- **Needs:** includes `change-record-template.md`.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `change-record-template.md`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Write implementation, verification, and rollback procedures.**

Use the change-record template for a real change in your lab, such as moving `lab-web` into its container. Every step needs a command and an expected result, and every verification needs evidence.

Then swap with a classmate. Have them run your procedures exactly as written, including the rollback, and note where they got stuck. Fix those places, and commit the change record to your repository.

## Lab walkthrough

The worked example in `change-record-template.md` matches the video. Its commands are consistent with earlier lessons: `systemctl stop`, `disable` and `enable --now`, `docker run --restart unless-stopped -p 80:80`, `curl -w '%{http_code}'` and `docker logs`. The container publishes to port 80 here because the nginx package used port 80; P2-V4 used 8080 for practice.

A simple way to grade it: your classmate should complete implementation, verification and rollback without asking a single question. Each question they had to ask is a defect to fix.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
