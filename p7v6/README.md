# P7-V6 · Human-in-the-Loop Approvals

**Stage 7: AI Integration** · Lesson 69 of 88

> Let an AI assistant resolve tickets by itself, and it confidently closes a laptop request with an article about slow laptops. Take its write access away: it proposes changes, a person sees the evidence in chat and approves or rejects, and an unanswered request expires with nothing changed.

## Goal

See why an assistant shouldn't write directly, turn write calls into proposals, send a change set with full evidence to named approvers in chat, act once and only on approval, expire unanswered requests, and record every decision.

## Before you start

- **Builds on:** P7-V5 (the drafting agent), P5-V2 (approvals and waits), P5-V8 (deciding versus doing)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Make every write action wait for a human to approve it in the chat channel.**

Take write access away from the assistant, and collect its proposals into one change set, with the evidence. Post it with links only the named approvers can use, and act once, only on approval. Expire anything unanswered, and show one rejected, one approved and one ignored, with the log.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `approvals.py`, `click_chat.py`, `kb_search.py`, `lab_mimic.py`, `larkfield.py`, `model.py`, `README.md`, `resolver.py`, `resolver_v1.py`, `tools.py`, `WORKSHEET.md`.

## Lab walkthrough

The approval time limit was two minutes for the video; in use it is 15. The lab chat has no buttons, so approvals are links signed for each approver; a real chat tool's buttons identify the person for you. For the three outcomes, keep the chat message, the help desk's state of the ticket before and after, and the row in `approvals.db` for each.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P7-V5](../p7v5/) · [All lessons](../README.md) · [P7-V7 →](../p7v7/)
