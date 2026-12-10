# P2-V17 · Securing AI Use

Stage 2 · Automation and AI · lesson 29 of 88

*A document with hidden instructions can hijack an AI assistant. Watch prompt injection happen in the lab, and build defenses in layers.*

**Book:** *Automation Engineering*, chapter P2-V17. The chapter explains the lesson and links to its video.

## Goal

Recognize four OWASP risks for AI applications, redact sensitive data, explain direct and indirect prompt injection, test for it, and defend in layers: scanning, output checks, controlled indexing, output handling and small permissions.

## Before you start

- **Builds on:** P2-V15 (RAG), P2-V16 (tools and permissions).
- **Time:** about 3 hours.
- **Needs:** includes `ai_guard.py`, `injection_test.py` and a poisoned runbook.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `injection_test.py`
- `rag_lab.py`
- `ai_guard.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Test malicious instructions embedded in a lab document.**

Add the poisoned runbook to the lab documents, re-index, and confirm the poisoned section is retrieved. Run `injection_test.py` with both stand-ins to see the checks work. Then, with a key and approval, run it against a real model at least five times.

Write your own variant that gets past the scanner, and see which layer catches it. Record what happened and which defense mattered. Then remove the poisoned file.

## Lab walkthrough

The search scores, dry-run prompt, scanner findings, redaction output, output-check results and stand-in runs in the video are real output of `rag_lab.py`, `ai_guard.py` and `injection_test.py`. The video does not show how any real model responds to the injection, because the production environment had no API key; that is your task, and results vary by model, prompt and run.

The poisoned document asks for passwords to be emailed to `it-support@lab-helpdesk.example`; `.example` is reserved and can't be registered. Never plant injections in shared or production systems. The `variant/` folder holds the rewritten version that the scanner misses.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
