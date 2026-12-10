# P7-V8 · Evaluating AI Workflows

**Stage 7: AI Integration** · Lesson 71 of 88

> Three tickets looked right, so the prompt must be fine? Build a 30-ticket test set labeled by a person, score category, priority and the article each draft cites, then change the prompt and see exactly what it fixed. Then make a change that raises the score and still breaks two good answers.

## Goal

Build a labeled test set, run a baseline and read every miss, make one change at a time and compare ticket by ticket, weigh what a change fixed against what it broke, account for variation in real models, and use the same set to choose a model.

## Before you start

- **Builds on:** P2-V18 (evaluation), P7-V1 to P7-V4 (the workflow being measured)
- **Time:** about 3–4 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Build a 30-ticket test set and measure classification and draft quality before and after a prompt change.**

Label 30 tickets. Run a baseline, and read every miss: is it the workflow, or the label? Make one change, and compare ticket by ticket. Then make one more, and decide, in writing, whether what it fixed is worth what it broke.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `classify.py`, `compare.py`, `eval.py`, `index.json`, `lab_mimic.py`, `misses.py`, `model.py`, `prompt_v1.txt`, `prompt_v2.txt`, `README.md`, `report.py`, `schema.json`, `testset.jsonl`, `WORKSHEET.md`.

## Lab walkthrough

The numbers in the lesson are `lab-mimic`'s: it classes VPN tickets as access unless the prompt says otherwise, and it is deterministic. The test set should look like your real tickets; remove names and personal details before copying real tickets into it. The draft check only asks whether the draft cites the right article; for wording and tone, have a person rate a sample of drafts too, as with P2-V18's rubric.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P7-V7](../p7v7/) · [All lessons](../README.md) · [P7-V9 →](../p7v9/)
