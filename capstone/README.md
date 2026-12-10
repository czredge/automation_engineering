# Capstone · Capstone: Deliver an AI-Powered Automation

**Professional Capstone** · Lesson 81 of 88

> A sponsor asks for an AI agent with admin rights so access requests are instant. Security says never. Find where the 3.5 days really go, then build an assistant that reads the request, checks the directory through an MCP server, and asks the group's owner to approve in chat before a narrowly scoped account makes the change. Evaluate it, attack it, break it on purpose, hand it over, and measure the pilot honestly.

## Goal

Deliver an AI-powered automation end to end: discovery, scope and a decision record with options, a build with read-only MCP access and owner approval, proven permissions, evaluation, security tests, deliberate failures, a tested handover, an honest pilot report, and a check of every rule from evidence.

## Before you start

- **Builds on:** The whole course, especially P5-V8, P6-V7, P7-V10 and P8-V7
- **Time:** about 40–60 hours
- Work inside your practice lab VM (P1-V4).

## Your project

**From a fictional company brief, discover the problem, then design, build and deliver an automation that integrates two systems through APIs and an MCP server, uses an AI assistant under human approval, and runs with monitoring and audit.**

Interview, measure, scope, and record your decisions. Build with a read-only MCP server, a narrow job for the model, and approvals by the decision's owner. Evaluate it, attack it, break it on purpose, hand it over, and measure the pilot. Hand in the discovery notes, scope, architecture and decision record, repository, evaluation and security test results, handover pack, value report, and a ten-minute walkthrough video of the whole delivery.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `access_assistant.py`, `access_pilot.csv`, `access_requests.csv`, `approvals.py`, `architecture.mmd`, `brief.md`, `catalog.json`, `check_capstone.py`, `click_chat.py`, `decisions.md`, `dir_log.py`, `evaluate.py`, `guard.py`, `handover/`, `index.json`, `kb_search.py`, `lab_mimic.py`, `larkfield.py`, `larkfield_mcp.py`, `last_chat.py`, `mermaid.json`, `model.py`, `monitor_rule.txt`, `new_request.py`, `notes.md`, `plant.py`, `prompt.txt`, `prompt_v2.txt`, `README.md`, `request_times.py`, `roles/`, `samples/`, `scope.md`, `security_tests.py`, `status.py`, `testset.jsonl`, `tools.py`, `value.py`, `value_report.md`, `WORKSHEET.md`.

## Lab walkthrough

The model failure and the directory outage are made with the lab's fault switches; the monitor alert, the FAILED message and the recovery are real. To use a real model, set `MODEL_URL` and `MODEL`, then re-run `evaluate.py` and `security_tests.py` before trusting it.

For the walkthrough video, follow the order of this chapter: the problem with its number, the decision record, one request end to end, the evaluation, the attacks, the failures, the handover findings, the value report and the five rules. Ten minutes is short; show evidence rather than code.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P8-V7](../p8v7/) · [All lessons](../README.md) · [D-V1 →](../dv1/)
