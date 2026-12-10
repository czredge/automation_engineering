# P7-V10 · Stage 7 Project: AI Ticket Triage Assistant

Stage 7 · AI Integration · lesson 73 of 88

*Build an AI assistant that reads a new help desk ticket through an MCP server, classifies it, finds the right article, drafts a reply, and waits for a person to approve in chat, with every step logged. Then judge it: injection tests, a 30-ticket evaluation, and a checker for "no write without approval". Along the way, the build finds a guardrail blocking a real answer, and a checker that was wrong.*

**Book:** *Automation Engineering*, chapter P7-V10. The chapter explains the lesson and links to its video.

## Goal

Combine everything in Stage 7 into one assistant with fixed steps in code, approval in chat and a full audit log; read what guardrails blocked as well as what passed; evaluate against targets set in advance; and check each rule from the logs.

## Before you start

- **Builds on:** All of Stage 7, P6-V3 (audit), P2-V19 (Project 2).
- **Time:** about 15–20 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `evaluate.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your project

**Connect an AI assistant to the ticketing system: it finds the records, drafts an update, waits for approval, and logs every action.**

Build the read-only MCP server, and send every change for approval with its evidence. Run the injection tests, and read what was blocked, not just what passed. Evaluate against targets you wrote down first. Then write one check per rule, and hand in the code, the MCP server, the evaluation report, the injection test results, an audit log sample, and a short demo video of one ticket from start to finish.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
