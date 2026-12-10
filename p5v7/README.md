# P5-V7 · Code or Low-Code?

**Stage 5: Workflow Automation Platforms** · Lesson 55 of 88

> The same integration exists twice: in Python, and as an n8n workflow. Make the same one-line change to both and compare the Git diffs: 2 lines against 36. Then decide five real-looking requests with written rules, not taste.

## Goal

Compare code and low-code honestly, see what a reviewer sees for each, list the questions that decide the choice, write them as rules, decide real requests with recorded facts, and design hybrids with clear ownership.

## Before you start

- **Builds on:** P4-V9 and P5-V1 (the two versions), P2-V3 (review)
- **Time:** about 2 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Decide code or low-code for five fictional requests, with reasons.**

Make one change both ways, and compare what a reviewer would see. Then write your team's rules down. Decide five requests, and say why for each. For every low-code choice, name the owner, the backup, and how changes are reviewed.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `change_n8n.py`, `decide.py`, `export_wf.py`, `README.md`, `requests.yaml`, `WORKSHEET.md`.

## Lab walkthrough

`decide.py` reads the facts in `requests.yaml` and applies one team's rules; change a fact, such as who maintains the sign-up form, and rerun it to see the decision move. Your rules will differ, and that is fine: the point is that they are written, applied consistently and open to argument.

How noisy the workflow diff is depends on how you export it. Stripping timestamps, ids and version history before committing helps, and some platforms have their own version control, but the review problem with long expressions remains.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P5-V6](../p5v6/) · [All lessons](../README.md) · [P5-V8 →](../p5v8/)
