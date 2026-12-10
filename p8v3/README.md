# P8-V3 · From Proof of Concept to Production

**Stage 8: Delivering Automation to the Business** · Lesson 76 of 88

> The demo works on two clean rows. On the real export it opens a ticket with no start date, tickets departments outside the pilot, and on the second night does it all again. Harden it against an automated checklist, then write the pilot plan and make the go/no-go call.

## Goal

Run a demo against real data and real schedules, turn what breaks into a readiness checklist, script as much of it as possible, harden the automation until it passes, write a pilot plan with stop rules, and get a go/no-go decision from the people who own it.

## Before you start

- **Builds on:** P8-V2 (the scope), P3-V6 (safe reruns), P3-V8 (validating input)
- **Time:** about 3–4 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Turn a working demo into a pilot plan with a hardening checklist and a go/no-go decision.**

Run the demo on the real export, then run it again, and write down everything that goes wrong. Turn it into a checklist, script what you can, and harden until it passes. Then write the pilot plan, with its stop rules, and get the decision from the people who own it.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `check_ready.py`, `count_prestart.py`, `demo.py`, `demo_export.csv`, `example_pilot_plan.md`, `hr_export.csv`, `larkfield.py`, `prestart.py`, `README.md`, `test_export.csv`, `WORKSHEET.md`.

## Lab walkthrough

The readiness checks create a few test tickets in the lab help desk each time they run, with "Test" in the title; close them afterwards. A good pilot plan fits on one page: who is in it, for how long, the measures and their targets from the scope, the stop rules, the open conditions with their owners and dates, and who decided.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P8-V2](../p8v2/) · [All lessons](../README.md) · [P8-V4 →](../p8v4/)
