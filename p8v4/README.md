# P8-V4 · Documentation and Handover

Stage 8 · Delivering Automation to the Business · Lesson 77 of 88

*Write the handover pack for a nightly automation: an architecture note, a runbook built around the failures that will really happen, and a support model. Then test it: another engineer breaks and fixes it using only the pack, and finds two things the builder missed.*

**Video:** this lesson's video is linked from chapter P8-V4 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Write a handover pack that lets another engineer support your automation, and test it with someone who didn't build it.

## Before you start

**Builds on:** P2-V8 (runbooks), P8-V3 (the hardened automation), P6-V3 (logs)

**Before you start:** Lab folder `p8v4`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`example_handover/README.md`](example_handover/README.md)
- [`example_handover/architecture.mmd`](example_handover/architecture.mmd)
- [`example_handover/architecture.png`](example_handover/architecture.png)
- [`example_handover/handover_test.md`](example_handover/handover_test.md)
- [`example_handover/runbook.md`](example_handover/runbook.md)
- [`example_handover/support.md`](example_handover/support.md)
- [`hr_export_renamed.csv`](hr_export_renamed.csv)
- [`hr_export_tonight.csv`](hr_export_tonight.csv)
- [`larkfield.py`](larkfield.py)
- [`mermaid.json`](mermaid.json)
- [`prestart.py`](prestart.py)

## Steps

1. Write the README: what it does and why, the owner and sponsor, when it runs, where the code, state, and log are, the accounts (names and where secrets are kept, never their values), personal data, and a diagram kept as text next to the code: 
```
mmdc -i example_handover/architecture.mmd -o architecture.png -w 2000 -b white -c mermaid.json
```
2. Write the runbook: how to run it and check it ran, then the three failures most likely to happen, each with what to look at and what to do. Try two of them: 
```
python prestart.py hr_export_tonight.csv                # a normal night
python prestart.py hr_export_renamed.csv --dry-run      # HR renamed a column
```
3. Write the support model: who supports what and when, how changes are decided, and when to stop it.
4. Give the pack to someone who didn't build it. Break three things in the lab, such as a failed night: 
```
curl -X POST localhost:8300/_lab/faults -H "content-type: application/json" -d '{"fail_next": 1}'
```
 Sit next to them without speaking while they fix each one using only the pack, and write down every moment they hesitate or search.
5. Change whatever they tripped over, in the pack or the code, and record it in the handover test.

## You're done when

- [ ] The README fits on one page, with a diagram, and no secret values.
- [ ] The runbook covers the failures that will really happen.
- [ ] Someone else fixed three breaks using only the pack, and you've changed what they tripped over.

## If it doesn't work

- **The renamed column rejects every row.** That's the failure to document: the runbook should say how to spot it and what to ask HR.
- **Your tester asks you questions.** Each question is a missing line in the pack. Write it down instead of answering, then add it.

## About this kit

Write a handover pack that lets another engineer support your automation, then test it with someone who didn't build it.

```bash
mmdc -i example_handover/architecture.mmd -o architecture.png -w 2000 -b white -c mermaid.json   # the architecture note's diagram
python prestart.py hr_export_tonight.csv                 # a normal night (with the lab's help desk and chat)
python prestart.py hr_export_renamed.csv --dry-run       # HR renamed a column: every row rejected
```

**The pack** (`example_handover/`)
- `README.md`: what it does and why, owner, sponsor, when it runs, code, state, log, accounts, personal data, and a diagram.
- `runbook.md`: run it, check it ran, and the failures that will happen, each with what to look at and what to do.
- `support.md`: who supports what and when, how changes are decided, when to stop it.
- `handover_test.md`: the second engineer's test, using only the pack, and what it changed.

**The handover test is the point.** Someone who didn't build it runs real scenarios with only the pack: a failed night, a changed export, "someone didn't get a ticket". In the video it found a missing runbook line, and a dry run that claimed HR had been told when nothing was sent.

To make a failed night in the lab: `curl -X POST localhost:8300/_lab/faults -H "content-type: application/json" -d '{"fail_next": 1}'`. People and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p8v3](../p8v3/) · [All lessons](../README.md) · [p8v5 →](../p8v5/)
