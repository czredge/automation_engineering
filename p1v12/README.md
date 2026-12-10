# P1-V12 · Stage 1 Project: Build, Break, Restore

**Stage 1: Systems Foundations** · Lesson 12 of 88

> Your first portfolio project: a small scheduled job in your practice lab that posts a ticket summary to chat. Break it on purpose, troubleshoot it layer by layer, restore it with evidence, and explain every step of one run.

## Goal

Build and document a small automation, cause one controlled failure, find the cause with evidence, restore it, and explain exactly what happens in one run.

## Before you start

- **Builds on:** All of Stage 1, especially P1-V3 (services), P1-V4 (the lab), P1-V7 (troubleshooting), P1-V8 (service accounts)
- **Time:** about 6–10 hours
- Work inside your practice lab VM (P1-V4).

## Your project

**Deliverables: architecture diagram, build notes, recovery evidence, troubleshooting explanation.**

Package everything in one folder with a README: the diagram, the build notes, the recovery evidence with timings, and the troubleshooting explanation. Keep it portfolio-safe: fictional names, lab addresses, and never a password or token, not even a lab one.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `install.sh`, `README.md`, `ticket-digest.service`, `ticket-digest.timer`, `ticket_digest.py`, `WORKSHEET.md`.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P1-V11](../p1v11/) · [All lessons](../README.md) · [P2-V1 →](../p2v1/)
