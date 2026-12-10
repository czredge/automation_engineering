# P5-V4 · Error Workflows and Alerting

**Stage 5: Workflow Automation Platforms** · Lesson 52 of 88

> Break the help desk to chat workflow on purpose. The first failure tells nobody. The alert workflow added next doesn't run either, because it was never switched on. Once it does, its chat alert fails too, since chat is what's broken, so the email is what gets through. Then retry the failed runs, and find the one that can't be retried.

## Goal

Make workflow failures visible with an error workflow, test that the alert itself works, send alerts through a channel that isn't the one that's broken, find every failed run, retry what can be retried, and plan for what can't.

## Before you start

- **Builds on:** P5-V1 (the workflow), P4-V5 (replay protection), P3-V5 (where failures are recorded)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Break one step on purpose, and make the workflow alert the owner and resume after the fix.**

Break a step on purpose, and see who finds out. Add an error workflow, and test that the alert really arrives, through a channel that isn't the one that's broken. Then find every failed run, retry what can be retried, and write down what can't.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `build_errors.py`, `executions.py`, `failed.py`, `mail.py`, `n8n_api.py`, `new_ticket.py`, `README.md`, `retry.py`, `workflow-errors.json`, `WORKSHEET.md`.

## Lab walkthrough

Chat failures were injected with the lab-only faults endpoint. Check that the error workflow is active before testing, then test it twice: once with chat working (the alert should arrive in chat and email) and once with chat broken (only email). Use `failed.py`, or n8n's API, to list failed runs with their retry status before and after you retry.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P5-V3](../p5v3/) · [All lessons](../README.md) · [P5-V5 →](../p5v5/)
