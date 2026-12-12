# P8-V6 · Measuring and Communicating Value

Stage 8 · Delivering Automation to the Business · Lesson 79 of 88

*A first draft says laptops on day one went from 35% to 83% and the automation saves 2,352 hours a year. Both numbers are wrong. Rebuild them like for like, with a comparison group, ranges for assumptions and the misses explained, then write the one-page report a leader can act on.*

**Video:** this lesson's video is linked from chapter P8-V6 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Turn run logs into a value report, with hours saved, errors avoided, and adoption, and honest caveats.

## Before you start

**Builds on:** P8-V2 (measures and baselines), P8-V5 (adoption), P3-V1 (payback)

**Before you start:** Lab folder `p8v6`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`example_value_report.md`](example_value_report.md)
- [`measures.py`](measures.py)
- [`pilot_adoption.csv`](pilot_adoption.csv)
- [`pilot_period.csv`](pilot_period.csv)
- [`pilot_run.log`](pilot_run.log)
- [`starters.csv`](starters.csv)
- [`value.py`](value.py)
- [`value_v1.py`](value_v1.py)

## Steps

1. Run the first draft, and write down everything wrong with it. Read its code: that's where its errors are. 
```
python value_v1.py
```
2. Compare like with like, and add a comparison group: the pilot was Warehouse only, so compare with Warehouse before, and use other teams in the same weeks to see whether something else changed. 
```
python value.py
```
3. Work out what it was worth: time (with a range for any assumption you couldn't time), errors avoided, adoption, and reliability. Count starter time in days, not invented money.
4. Check each success measure against its target, and explain every miss. Say what one more miss would do to a sample of 12.
5. Write one page: the result and the ask in one line, then the table, then the caveats in plain words. For every number, note where it came from.

## You're done when

- [ ] You've listed what's wrong with the first draft.
- [ ] Your numbers compare like with like, against a comparison group, with ranges for assumptions.
- [ ] Every miss is explained, and the report leads with the answer and the ask.

## If it doesn't work

- **The result looks too good.** Check the baseline and any multiplier. Don't extrapolate a four-week pilot to a year with a factor nobody can explain.
- **You have no comparison group.** Say so in the caveats: you can't rule out "it would have improved anyway".

## About this kit

Turn the pilot's data and run logs into a value report a leader can act on, with honest caveats.

```bash
python value_v1.py      # a first draft: the wrong baseline, and a made-up multiplier
python value.py         # like for like: Warehouse before vs during, other teams as a comparison, plus logs and adoption
```

**The data** (fictional): `starters.csv` (last quarter, all teams), `pilot_period.csv` (the 4 pilot weeks, all teams), `pilot_run.log` (the nightly runs), `pilot_adoption.csv` (did managers answer).

**What makes the numbers honest**
- **Like for like:** the pilot was Warehouse only, so compare with Warehouse before, not with everyone.
- **A comparison group:** other teams in the same weeks show whether something else (more laptops in stock, the season) caused the change.
- **Show your assumptions:** minutes per ticket weren't timed, so give a range. Count starter time in days, not invented money.
- **Small samples:** 12 starters; say what one more miss would do.
- **Explain the misses:** a late contract, a laptop that had to be ordered.
- **Don't extrapolate a 4-week pilot to a year** with multipliers nobody can explain.

**The report** (`example_value_report.md`): one line with the result and the ask, the measures against the targets, what it was worth, adoption and reliability, caveats, and the decision you need.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p8v5](../p8v5/) · [All lessons](../README.md) · [p8v7 →](../p8v7/)
