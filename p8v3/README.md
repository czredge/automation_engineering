# P8-V3 · From Proof of Concept to Production

Stage 8 · Delivering Automation to the Business · lesson 76 of 88

*The demo works on two clean rows. On the real export it opens a ticket with no start date, tickets departments outside the pilot, and on the second night does it all again. Harden it against an automated checklist, then write the pilot plan and make the go/no-go call.*

**Book:** *Automation Engineering*, chapter P8-V3. The chapter explains the lesson and links to its video.

## Goal

Run a demo against real data and real schedules, turn what breaks into a readiness checklist, script as much of it as possible, harden the automation until it passes, write a pilot plan with stop rules, and get a go/no-go decision from the people who own it.

## Before you start

- **Builds on:** P8-V2 (the scope), P3-V6 (safe reruns), P3-V8 (validating input).
- **Time:** about 3–4 hours.
- **Needs:** includes `prestart.py` and `check_ready.py`.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Turn a working demo into a pilot plan with a hardening checklist and a go/no-go decision.**

Run the demo on the real export, then run it again, and write down everything that goes wrong. Turn it into a checklist, script what you can, and harden until it passes. Then write the pilot plan, with its stop rules, and get the decision from the people who own it.

## Lab walkthrough

The readiness checks create a few test tickets in the lab help desk each time they run, with "Test" in the title; close them afterwards. A good pilot plan fits on one page: who is in it, for how long, the measures and their targets from the scope, the stop rules, the open conditions with their owners and dates, and who decided.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
