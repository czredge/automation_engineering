# P7-V10 · Stage 7 Project: AI Ticket Triage Assistant

**Stage 7: AI Integration** · Lesson 73 of 88

> Build an AI assistant that reads a new help desk ticket through an MCP server, classifies it, finds the right article, drafts a reply, and waits for a person to approve in chat, with every step logged. Then judge it: injection tests, a 30-ticket evaluation, and a checker for "no write without approval". Along the way, the build finds a guardrail blocking a real answer, and a checker that was wrong.

## Goal

Combine everything in Stage 7 into one assistant with fixed steps in code, approval in chat and a full audit log; read what guardrails blocked as well as what passed; evaluate against targets set in advance; and check each rule from the logs.

## Before you start

- **Builds on:** All of Stage 7, P6-V3 (audit), P2-V19 (Project 2)
- **Time:** about 15–20 hours
- Work inside your practice lab VM (P1-V4).

## Your project

**Connect an AI assistant to the ticketing system: it finds the records, drafts an update, waits for approval, and logs every action.**

Build the read-only MCP server, and send every change for approval with its evidence. Run the injection tests, and read what was blocked, not just what passed. Evaluate against targets you wrote down first. Then write one check per rule, and hand in the code, the MCP server, the evaluation report, the injection test results, an audit log sample, and a short demo video of one ticket from start to finish.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `approvals.py`, `assistant.py`, `audit.py`, `check_project.py`, `click_chat.py`, `evaluate.py`, `guard.py`, `helpdesk_mcp.py`, `index.json`, `injection_tests.py`, `kb_search.py`, `lab_mimic.py`, `larkfield.py`, `last_chat.py`, `model.py`, `new_ticket.py`, `plant.py`, `planted.json`, `prompt.txt`, `README.md`, `rules.py`, `samples/`, `schema.json`, `targets.json`, `testset.jsonl`, `tools.py`, `triage.py`, `WORKSHEET.md`.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P7-V9](../p7v9/) · [All lessons](../README.md) · [P8-V1 →](../p8v1/)
