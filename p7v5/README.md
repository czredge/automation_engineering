# P7-V5 · Agents: Planning, Tools and Limits

**Stage 7: AI Integration** · Lesson 68 of 88

> An agent decides its own next step: look up the ticket, search the knowledge base, write a draft. Give it limits and watch them work: a search that repeats until the step limit stops it, and a slow model stopped by the timeout. Then build the same job without an agent, and see why that's often the better choice.

## Goal

Build an agent loop with read-only tools, limit steps, total time and each model call, hand over to a person when a limit is hit, log every step, and decide when fixed steps in code beat an agent.

## Before you start

- **Builds on:** P2-V16 (workflows and agents), P7-V2 (tool calling), P7-V4 (the knowledge base)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Build an agent that drafts a ticket resolution in at most five steps, and log each step.**

Give it read-only tools and three limits: steps, total time, and each model call. Log every step, and try it on five tickets, including one with no article and one with a slow model. Then build the same job with fixed steps, and decide which one you would run in production.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `agent.py`, `kb_search.py`, `lab_mimic.py`, `larkfield.py`, `model.py`, `pipeline.py`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

The repeated search and the delay are scripted in `lab-mimic`; its README shows how to switch them on. For a real model, use a local server with a model that supports tool calling. Compare the two versions in a small table: drafts produced, handovers, model calls, total time and wrong articles, across the same five tickets. One earlier run in the lesson failed because of a bug in the stand-in itself; it was fixed and removed from the step log.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P7-V4](../p7v4/) · [All lessons](../README.md) · [P7-V6 →](../p7v6/)
