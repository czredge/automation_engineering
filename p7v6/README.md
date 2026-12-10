# P7-V6 · Human-in-the-Loop Approvals

Stage 7 · AI Integration · lesson 69 of 88

*Let an AI assistant resolve tickets by itself, and it confidently closes a laptop request with an article about slow laptops. Take its write access away: it proposes changes, a person sees the evidence in chat and approves or rejects, and an unanswered request expires with nothing changed.*

**Book:** *Automation Engineering*, chapter P7-V6. The chapter explains the lesson and links to its video.

## Goal

See why an assistant shouldn't write directly, turn write calls into proposals, send a change set with full evidence to named approvers in chat, act once and only on approval, expire unanswered requests, and record every decision.

## Before you start

- **Builds on:** P7-V5 (the drafting agent), P5-V2 (approvals and waits), P5-V8 (deciding versus doing).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `approvals.db`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Make every write action wait for a human to approve it in the chat channel.**

Take write access away from the assistant, and collect its proposals into one change set, with the evidence. Post it with links only the named approvers can use, and act once, only on approval. Expire anything unanswered, and show one rejected, one approved and one ignored, with the log.

## Lab walkthrough

The approval time limit was two minutes for the video; in use it is 15. The lab chat has no buttons, so approvals are links signed for each approver; a real chat tool's buttons identify the person for you. For the three outcomes, keep the chat message, the help desk's state of the ticket before and after, and the row in `approvals.db` for each.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
