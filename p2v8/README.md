# P2-V8 · Technical Communication

**Stage 2: Automation and AI** · Lesson 20 of 88

> The best fix is useless if nobody can repeat it. Write tickets, change records and runbooks with implementation, verification and rollback steps that people will actually follow.

## Goal

Write for the reader under pressure: useful tickets, change records, runbooks with checks and rollback, clear diagrams and handovers, and records that work as evidence.

## Before you start

- **Builds on:** P2-V3 (reviews), P2-V4 (the `lab-web` container)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Write implementation, verification, and rollback procedures.**

Use the change-record template for a real change in your lab, such as moving `lab-web` into its container. Every step needs a command and an expected result, and every verification needs evidence.

Then swap with a classmate. Have them run your procedures exactly as written, including the rollback, and note where they got stuck. Fix those places, and commit the change record to your repository.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `change-record-template.md`, `README.md`.

## Lab walkthrough

The worked example in `change-record-template.md` matches the video. Its commands are consistent with earlier lessons: `systemctl stop`, `disable` and `enable --now`, `docker run --restart unless-stopped -p 80:80`, `curl -w '%{http_code}'` and `docker logs`. The container publishes to port 80 here because the nginx package used port 80; P2-V4 used 8080 for practice.

A simple way to grade it: your classmate should complete implementation, verification and rollback without asking a single question. Each question they had to ask is a defect to fix.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V7](../p2v7/) · [All lessons](../README.md) · [P2-V9 →](../p2v9/)
