# P8-V2 · Scoping and Success Measures

Stage 8 · Delivering Automation to the Business · Lesson 75 of 88

*"Faster onboarding" can't be measured. Turn a discovery into a one-page scope: the problem with a number, what's in and out (including the chatbot that was asked for), the constraints, and three success measures defined as code, with baselines measured from the department's own data.*

**Video:** this lesson's video is linked from chapter P8-V2 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Write a one-page scope with three measurable success criteria.

## Before you start

**Builds on:** P8-V1 (the discovery)

**Before you start:** Lab folder `p8v2`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`example_scope.md`](example_scope.md)
- [`measures.py`](measures.py)
- [`scope_v1.md`](scope_v1.md)
- [`starters.csv`](starters.csv)
- [`template_scope.md`](template_scope.md)

## Steps

1. Read the first draft, and note what in it can't be measured: 
```
cat scope_v1.md
```
2. Write the problem in one or two sentences, with a number from discovery. Name the sponsor and the users.
3. List what's in scope and what's out, including what the sponsor first asked for if you're not doing it, and when you'd revisit it. Carry the constraints forward from discovery.
4. Write three success measures. For each: the exact rule, the code that computes it, the baseline, the target, and the date you'll check. Run them on the baseline data: 
```
python measures.py starters.csv "last quarter"
```
5. List the assumptions your pilot must test, and who signs off. If it's longer than a page, cut.

## You're done when

- [ ] The scope fits on one page, and its problem statement has a number.
- [ ] Each of the three measures has a definition someone else can run, a measured baseline, a target, and a date.
- [ ] What's out of scope, the constraints, the assumptions, and who signs off are all written down.

## If it doesn't work

- **A measure reads like "faster onboarding".** It needs all four parts. "Laptop ready on day one: 35% → 80%" has them.
- **You're not sure where a target should come from.** Set it with the sponsor, from what the business needs, not from what's easy to hit. The lesson's targets are examples for the lab.

## About this kit

Turn the discovery into a one-page scope with three measurable success criteria.

```bash
cat scope_v1.md                       # a first draft: nothing in it can be measured
python measures.py starters.csv "last quarter"    # the three measures, defined as code, and their baselines
```

**A measure is ready when it has:** a definition someone else can run (here, `measures.py`), a baseline you measured, a target, and a date to check it.
"Faster onboarding" has none of these; "laptop ready on day one: 35% → 80%" has all four.

**Out of scope is part of the scope.** Write down what people will ask for that you're not doing (the chatbot), and when you'd revisit it.

**Constraints and assumptions:** constraints you must work within (contract first, personal data stays inside, CSV only); assumptions you'll test in the pilot (contracts are signed early enough; managers answer in time).

`example_scope.md` is one worked answer (about 300 words: one page). `template_scope.md` is a blank to start from. All people and numbers are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p8v1](../p8v1/) · [All lessons](../README.md) · [p8v3 →](../p8v3/)
