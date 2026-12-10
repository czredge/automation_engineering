# P5-V2 · Building a Multi-Step Workflow

**Stage 5: Workflow Automation Platforms** · Lesson 50 of 88

> Build a laptop request in n8n: a form, a manager lookup, an approval email, a wait, then a ticket, a rejection or an escalation. The first approval link is broken by one character, the manager gets "Invalid token", and two minutes later the workflow reports that the manager never answered.

## Goal

Draw a process with every ending, build a workflow with a form trigger, a lookup, an approval email and a wait, branch three ways, test every branch including "no answer", and decide who should really be allowed to approve.

## Before you start

- **Builds on:** P5-V1 (n8n), P3-V1 (mapping a process)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Build a laptop-request workflow with a manager approval step.**

Draw the process with all three endings, then build it: form, lookup, email, wait and switch. Run every ending for real, including no answer. Then click a link twice, and decide who should really be allowed to approve.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `build_laptop.py`, `click.py`, `executions.py`, `laptop-request.json`, `mail.py`, `managers.js`, `n8n_api.py`, `README.md`, `submit_form.py`, `WORKSHEET.md`.

## Lab walkthrough

The form was filled in and the links clicked in a real browser, driven by Playwright (`submit_form.py` and `click.py`), so the runs can be repeated. Use a short wait limit, such as two minutes, while testing, so the "no answer" branch doesn't take days; set the real limit before anyone uses it.

The department-to-manager table lives in the Code node to keep the lab small; in practice it comes from the directory or the HR system.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P5-V1](../p5v1/) · [All lessons](../README.md) · [P5-V3 →](../p5v3/)
