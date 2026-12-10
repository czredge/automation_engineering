# P8-V6 · Measuring and Communicating Value

**Stage 8: Delivering Automation to the Business** · Lesson 79 of 88

> A first draft says laptops on day one went from 35% to 83% and the automation saves 2,352 hours a year. Both numbers are wrong. Rebuild them like for like, with a comparison group, ranges for assumptions and the misses explained, then write the one-page report a leader can act on.

## Goal

Find the errors in an optimistic value report, compare like with like, add a comparison group and rule out other explanations, report value in the business's units with ranges for assumptions, and write a one-page report that leads with the answer and the ask.

## Before you start

- **Builds on:** P8-V2 (measures and baselines), P8-V5 (adoption), P3-V1 (payback)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Turn run logs into a value report: hours saved, errors avoided and adoption, with honest caveats.**

Start by finding everything wrong with the first draft. Then compare like with like, and add a comparison group. Work out what it was worth, with a range wherever you assumed something. Then write one page: the answer and the ask first, the table, and the caveats in plain words.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `example_value_report.md`, `measures.py`, `pilot_adoption.csv`, `pilot_period.csv`, `pilot_run.log`, `README.md`, `starters.csv`, `value.py`, `value_v1.py`, `WORKSHEET.md`.

## Lab walkthrough

A comparison group in the same period is the simplest protection against "it would have improved anyway". When you can't have one, say so in the caveats. For every number in your report, keep a note of where it came from (which script, which data, which assumption); the first draft's errors were found by reading its code.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P8-V5](../p8v5/) · [All lessons](../README.md) · [P8-V7 →](../p8v7/)
