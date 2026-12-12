# P3-V1 · What to Automate and What Not To

Stage 3 · Automation Foundations · Lesson 32 of 88

*Three months of help desk tickets, scored with two small scripts. The task that eats the most hours turns out to be a poor candidate, the best one needs no code at all, and the riskiest is exactly the one to automate.*

**Video:** this lesson's video is linked from chapter P3-V1 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Map a help desk's top tasks, score each for time saved, payback, and risk, and pick the first one to automate.

## Before you start

**Builds on:** P2-V2 (Python reports), P2-V8 (writing for decisions)

**Before you start:** Lab folder `p3v1` (includes the ticket export, `hours.py` and `tasks.yaml`). Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`hours.py`](hours.py)
- [`make_tickets.py`](make_tickets.py)
- [`process-map-template.md`](process-map-template.md)
- [`score.py`](score.py)
- [`tasks.yaml`](tasks.yaml)
- [`tickets.csv`](tickets.csv)

## Steps

1. Set up, recreate the ticket export, and see where the hours go. The export is generated with a fixed seed, so you get exactly the lesson's numbers. 
```
python3 -m venv venv && ./venv/bin/pip install pyyaml
./venv/bin/python make_tickets.py
./venv/bin/python hours.py
```
2. List the five categories that take the most hours per month. For each, read the median, the p90, and the number of resolution paths next to the hours: many hours with one path points to automation; many paths points to judgment work.
3. Map the new-hire setup with `process-map-template.md`. Mark each step: the same every time, needs a decision, or needs approval.
4. Edit `tasks.yaml` with your own judgments, and score the tasks. Change one estimate, such as the upkeep hours for new-hire setup, and watch the ranking move. 
```
./venv/bin/python score.py
```
5. Pick one task to automate first, and write three sentences: what it saves, what could go wrong at scale, and how you'd know it's working. Say what you'd leave manual, and why.

## You're done when

- [ ] You've named the top five categories by hours, and which of them need judgment.
- [ ] The new-hire setup is mapped step by step, with its approvals marked.
- [ ] You've picked a first task from the scores, and written why, and what you'd leave manual.

## If it doesn't work

- **Your numbers differ from the lesson's.** Recreate `tickets.csv` with `make_tickets.py`: it uses a fixed seed, so the data is the same every time.
- **`score.py` fails on `import yaml`.** Run it with the virtual environment's Python, `./venv/bin/python`, where PyYAML is installed.

## About this kit

A fictional help desk (Larkfield Supply) exported three months of tickets. Find where the time goes, then decide what's worth automating.

```bash
python3 -m venv venv && ./venv/bin/pip install pyyaml
./venv/bin/python make_tickets.py   # recreates tickets.csv (seeded: same data every time)
./venv/bin/python hours.py           # tickets, minutes, hours and resolution paths per category
./venv/bin/python score.py           # hours saved, payback and a decision per task, from tasks.yaml
```

| File | What it is |
|---|---|
| `tickets.csv` | the fictional ticket export: id, opened, category, minutes, resolution |
| `hours.py` | where the time goes |
| `tasks.yaml` | the help desk lead's judgments: share of time saved, build and upkeep hours, risk |
| `score.py` | turns hours and judgments into payback and a decision |
| `process-map-template.md` | map one task step by step before you automate it |
| `WORKSHEET.md` | the task |

All names and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p2v19](../p2v19/) · [All lessons](../README.md) · [p3v2 →](../p3v2/)
