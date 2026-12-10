# P8-V4 · Documentation and Handover

**Stage 8: Delivering Automation to the Business** · Lesson 77 of 88

> Write the handover pack for a nightly automation: an architecture note, a runbook built around the failures that will really happen, and a support model. Then test it: another engineer breaks and fixes it using only the pack, and finds two things the builder missed.

## Goal

Write a README that answers first-day questions, keep the architecture diagram as text next to the code, build a runbook from real failures, write an honest support model, and test the pack by having someone else use it alone.

## Before you start

- **Builds on:** P2-V8 (runbooks), P8-V3 (the hardened automation), P6-V3 (logs)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Write a handover pack that lets another engineer support your automation.**

Write a one-page README with a diagram, a runbook built from the failures that will really happen, and a support model: who, what, when, and when to stop it. Then break three things in the lab, and let someone else fix them using only your pack. Change whatever they trip over.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `example_handover/`, `hr_export_renamed.csv`, `hr_export_tonight.csv`, `larkfield.py`, `mermaid.json`, `prestart.py`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

The README's table in the lesson shows the lab's own client names and scopes; never put secret values in a handover pack, only where they are kept. When you test the pack, sit next to your tester without speaking, and write down every moment they hesitate or search: each one is a missing line in the runbook.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P8-V3](../p8v3/) · [All lessons](../README.md) · [P8-V5 →](../p8v5/)
