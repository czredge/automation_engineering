# P2-V19 · Stage 2 Projects

Stage 2 · Automation and Ai · Lesson 31 of 88

*Two portfolio projects that prove real skills: a configuration change made the way a team would, through Git, CI, automation and a tested rollback; and a read-only assistant that answers questions about help desk tickets, cites its evidence, and gets checked before anyone acts.*

**Video:** this lesson's video is linked from chapter P2-V19 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Combine Part A into a reviewed, validated, reversible configuration change, and Part B into a read-only ticket assistant whose answers are evidence-based, structured, and verified.

## Before you start

**Builds on:** All of Stage 2; Project 1 setup in *Start Project 1*

**Before you start:** Lab folder `p2v19` (includes the reference runs for both projects). Time: about 15–25 hours for both projects.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`project2/helpdesk.py`](project2/helpdesk.py)
- [`project2/ticket_assistant.py`](project2/ticket_assistant.py)
- [`project2/urgent.json`](project2/urgent.json)
- [`project2/verify.py`](project2/verify.py)
- [`project2/vpn.json`](project2/vpn.json)
- [`stage2-p1-example.zip`](stage2-p1-example.zip)
- [`stage2-project-brief.md`](stage2-project-brief.md)

## Steps

**Project 1: a repeatable configuration change**

1. Choose one configuration change, and put it in Git, with its rollback. The reference example is an SSH hardening drop-in with Ansible: unzip `stage2-p1-example.zip` and read it first.
2. Add CI that fails a deliberately broken branch, and passes the fixed one.
3. Show idempotency (two runs: changes, then none), error handling, verification of the effective state (for SSH, `sshd -T`), and a tested rollback.

**Project 2: a read-only ticket assistant**

1. Build a read-only assistant for your practice lab's tickets: a read-only client, evidence for every claim, and JSON output checked automatically. The reference in `project2/` is a labeled rule-based stand-in; `helpdesk.py` reads `~/practice-lab/.env`.
2. Plant at least one injected instruction in a ticket, and show the assistant ignores it.
3. Add a verifier that re-reads each cited ticket, and evaluate the assistant on questions with known answers, five runs each.

**Hand in both**

1. For each project: the source, a README (what it does, how to run it, how to roll it back), sample inputs and outputs, and validation results.
2. Explain every wrong or uncertain AI answer: what it said, what was true, how you found out, why it probably happened, and what you changed. HD-7 in the lesson is an example.

## You're done when

- [ ] Project 1's CI fails the broken branch and passes the fixed one, and you've shown two runs and a tested rollback.
- [ ] Project 2 cites a ticket for every claim, ignores the planted instruction, and its verifier re-reads every cited ticket.
- [ ] You've evaluated Project 2 on questions with known answers, five runs each.
- [ ] Neither repository has secrets or real data, in its files or in its history.

## If it doesn't work

- **`helpdesk.py` can't authenticate.** It reads the lab's credentials from `~/practice-lab/.env`. Check the folder exists, as set up in P1-V4, and that the services are running.
- **A secret turns up in an old commit.** Deleting the file doesn't remove it from history. Rotate the secret, then rewrite the history or start a clean repository, and check again.

## About this kit

Two projects, one hand-in. Everything you need is in `stage2-project-brief.md` (requirements as checklists, reference evidence, hand-in and assessment).

- **Project 1:** a repeatable configuration change through Git and a validation pipeline. Reference example: `stage2-p1-example.zip` (an SSH hardening drop-in with Ansible, rollback, and a CI workflow).
- **Project 2:** a read-only assistant that answers questions about the fictional tickets in your practice lab's help desk, with evidence, and a verifier. Reference: `project2/` (a labeled rule-based stand-in; `helpdesk.py` reads `~/practice-lab/.env`).

Lab systems and fictional data only. No secrets in the repository, including its history.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p2v18](../p2v18/) · [All lessons](../README.md) · [p3v1 →](../p3v1/)
