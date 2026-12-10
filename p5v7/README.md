# P5-V7 · Code or Low-Code?

Stage 5 · Workflow Automation Platforms · lesson 55 of 88

*The same integration exists twice: in Python, and as an n8n workflow. Make the same one-line change to both and compare the Git diffs: 2 lines against 36. Then decide five real-looking requests with written rules, not taste.*

**Book:** *Automation Engineering*, chapter P5-V7. The chapter explains the lesson and links to its video.

## Goal

Compare code and low-code honestly, see what a reviewer sees for each, list the questions that decide the choice, write them as rules, decide real requests with recorded facts, and design hybrids with clear ownership.

## Before you start

- **Builds on:** P4-V9 and P5-V1 (the two versions), P2-V3 (review).
- **Time:** about 2 hours.
- **Needs:** includes `requests.yaml` and `decide.py`.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `decide.py`
- `requests.yaml`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Decide code or low-code for five fictional requests, with reasons.**

Make one change both ways, and compare what a reviewer would see. Then write your team's rules down. Decide five requests, and say why for each. For every low-code choice, name the owner, the backup, and how changes are reviewed.

## Lab walkthrough

The full log is in `runs.log`. `decide.py` reads the facts in `requests.yaml` and applies one team's rules; change a fact, such as who maintains the sign-up form, and rerun it to see the decision move. Your rules will differ, and that is fine: the point is that they are written, applied consistently and open to argument.

How noisy the workflow diff is depends on how you export it. Stripping timestamps, ids and version history before committing helps, and some platforms have their own version control, but the review problem with long expressions remains.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
