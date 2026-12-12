# P5-V7 · Code or Low-Code?

Stage 5 · Workflow Automation Platforms · Lesson 55 of 88

*The same integration exists twice: in Python, and as an n8n workflow. Make the same one-line change to both and compare the Git diffs: 2 lines against 36. Then decide five real-looking requests with written rules, not taste.*

**Video:** this lesson's video is linked from chapter P5-V7 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Decide code or low-code for five fictional requests, with reasons.

## Before you start

**Builds on:** P4-V9 and P5-V1 (the two versions), P2-V3 (review)

**Before you start:** Lab folder `p5v7` (includes `requests.yaml` and `decide.py`). Time: about 2 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`change_n8n.py`](change_n8n.py)
- [`decide.py`](decide.py)
- [`export_wf.py`](export_wf.py)
- [`requests.yaml`](requests.yaml)

## Steps

1. Put both versions of ticket-to-chat in Git: the Python `bridge.py` from P4-V9, and the n8n workflow, exported: 
```
mkdir repo && cd repo && git init
cp ../../p4v9/bridge.py . && python ../export_wf.py "Ticket to chat" ticket-to-chat.json
git add -A && git commit -m "both versions"
```
2. Make the same one-line change to the chat text both ways: in `bridge.py`, and in n8n (the editor, or `python ../change_n8n.py`). Export again, and compare what a reviewer sees: 
```
git diff --stat; git diff
```
3. Run `decide.py`, and note whether you agree with each choice. Change one fact in `requests.yaml`, such as who maintains the sign-up form, and rerun it to see the decision move.
4. Write your own team's rules down, add two requests from your own work, and decide all of them, with a reason for each.
5. For every low-code choice, write who owns it, where the workflow is backed up, and how a change is reviewed. Then price the platform for one year: hosting, licenses, and someone to keep it updated.

## You're done when

- [ ] You've compared the two diffs, and said whether a reviewer could approve the workflow change from its diff alone.
- [ ] Your rules are written down, and each request has a decision with reasons.
- [ ] Every low-code choice has an owner, a backup, and a review process.

## If it doesn't work

- **The workflow diff is mostly noise.** Strip timestamps, ids, and version history before committing. The long expressions stay hard to review; that's part of the finding.

## About this kit

Two pieces of evidence and one decision table.

```bash
# 1. the same change, two ways, in Git
mkdir repo && cd repo && git init
cp ../../p4v9/bridge.py . && python ../export_wf.py "Ticket to chat" ticket-to-chat.json && git add -A && git commit -m "both versions"
# change the chat text in bridge.py; then in n8n (editor, or python ../change_n8n.py); export again
git diff --stat; git diff

# 2. five requests, the team's rules
python decide.py
```

| File | What it is |
|---|---|
| `export_wf.py` | exports an n8n workflow as JSON for Git |
| `change_n8n.py` | makes the same text change in the n8n workflow |
| `requests.yaml` | five fictional requests: who maintains it, volume, logic, risk, how often it changes |
| `decide.py` | applies the rules and prints a choice with reasons |
| `WORKSHEET.md` | the task |

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p5v6](../p5v6/) · [All lessons](../README.md) · [p5v8 →](../p5v8/)
