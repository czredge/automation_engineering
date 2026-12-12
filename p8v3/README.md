# P8-V3 · From Proof of Concept to Production

Stage 8 · Delivering Automation to the Business · Lesson 76 of 88

*The demo works on two clean rows. On the real export it opens a ticket with no start date, tickets departments outside the pilot, and on the second night does it all again. Harden it against an automated checklist, then write the pilot plan and make the go/no-go call.*

**Video:** this lesson's video is linked from chapter P8-V3 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Turn a working demo into a pilot plan with a hardening checklist and a go/no-go decision.

## Before you start

**Builds on:** P8-V2 (the scope), P3-V6 (safe reruns), P3-V8 (validating input)

**Before you start:** Lab folder `p8v3` (includes `prestart.py` and `check_ready.py`). Time: about 3–4 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`check_ready.py`](check_ready.py)
- [`count_prestart.py`](count_prestart.py)
- [`demo.py`](demo.py)
- [`demo_export.csv`](demo_export.csv)
- [`example_pilot_plan.md`](example_pilot_plan.md)
- [`hr_export.csv`](hr_export.csv)
- [`larkfield.py`](larkfield.py)
- [`prestart.py`](prestart.py)
- [`test_export.csv`](test_export.csv)

## Steps

1. Run the demo on clean data, then on tonight's real export, then again as tomorrow night would, and list every problem: 
```
python demo.py demo_export.csv
python demo.py hr_export.csv
python demo.py hr_export.csv && python count_prestart.py <last ticket before the runs>
```
2. Write a hardening checklist: for each item, how you'll show it's done (a test, a log, or a person). Run the automated checks on the demo: 
```
python check_ready.py demo.py
```
3. Harden until the automated checks pass: idempotency, validation, pilot scope, logging, least privilege, and secrets. Run the hardened version twice, then check it: 
```
python prestart.py hr_export.csv
python prestart.py hr_export.csv       # run again: nothing new
python check_ready.py prestart.py
```
4. Note which items only a person can check, and get them done. Close the test tickets the readiness checks create (they have "Test" in the title).
5. Write the pilot plan on one page: who's in it, for how long, the measures and targets from the scope, the stop rules, and the open conditions with owners and dates. Then get the go/no-go decision from the people who own it.

## You're done when

- [ ] Every problem from the real runs is on the checklist, with how it's shown to be done.
- [ ] `check_ready.py` says NO-GO for the demo, and GO for the hardened version.
- [ ] Your pilot plan has stop rules, and a decision with conditions and who decided.

## If it doesn't work

- **The second night creates everyone's tickets again.** The demo has no memory. The hardened version records each starter's ticket in a state database, and posts with an idempotency key.
- **Your help desk fills up with tickets called "Test".** The readiness checks create a few each time they run. Close them afterwards.

## About this kit

A demo that works on two clean rows is not ready for real people. Find out what breaks, harden it, and decide whether to start a pilot.

```bash
python demo.py demo_export.csv         # the proof of concept: two clean rows, two tickets, two chat messages
python demo.py hr_export.csv           # tonight's real export: a ticket with no start date, and departments outside the pilot
python demo.py hr_export.csv && python count_prestart.py <last ticket before the runs>   # tomorrow night: everyone again
python check_ready.py demo.py          # the automated hardening checks: NO-GO
python prestart.py hr_export.csv       # the hardened version: pilot only, bad rows rejected and reported, once per starter
python prestart.py hr_export.csv       # run again: nothing new
python check_ready.py prestart.py      # GO, if the manual items are done too
```

**What the hardening covers** (`prestart.py`)
- **Idempotency:** a small state database records each starter's ticket and whether the manager was asked; chat posts carry an idempotency key.
- **Validation:** required fields, real dates, start after contract; bad rows are rejected and HR is told, once.
- **Pilot scope:** `PILOT_DEPARTMENTS` (Warehouse by default).
- **Logging:** every ticket, question and rejection in `prestart.log`, plus a summary line per run.
- **Least privilege and secrets:** a create-only help desk client and the chat bot token, both read from the lab's secrets folder.

**Demo vs production**: real data (blanks, other departments), running every night (duplicates), failure halfway (partial work), and someone other than you running it.

`example_pilot_plan.md` has the hardening checklist (automated and manual items) and the go/no-go decision. The scripts expect the lab's help desk (:8200) and chat (:8300, with a `managers` channel). People and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p8v2](../p8v2/) · [All lessons](../README.md) · [p8v4 →](../p8v4/)
