# P2-V17 · Securing AI Use

**Stage 2: Automation and AI** · Lesson 29 of 88

> A document with hidden instructions can hijack an AI assistant. Watch prompt injection happen in the lab, and build defenses in layers.

## Goal

Recognize four OWASP risks for AI applications, redact sensitive data, explain direct and indirect prompt injection, test for it, and defend in layers: scanning, output checks, controlled indexing, output handling and small permissions.

## Before you start

- **Builds on:** P2-V15 (RAG), P2-V16 (tools and permissions)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Test malicious instructions embedded in a lab document.**

Add the poisoned runbook to the lab documents, re-index, and confirm the poisoned section is retrieved. Run `injection_test.py` with both stand-ins to see the checks work. Then, with a key and approval, run it against a real model at least five times.

Write your own variant that gets past the scanner, and see which layer catches it. Record what happened and which defense mattered. Then remove the poisoned file.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with the files below.

In `lab/`: `ai_guard.py`, `docs/`, `injection_test.py`, `questions.txt`, `rag_lab.py`, `sample_ticket.txt`, `variant/`.

## Lab walkthrough

The search scores, dry-run prompt, scanner findings, redaction output, output-check results and stand-in runs in the video are real output of `rag_lab.py`, `ai_guard.py` and `injection_test.py`. The video does not show how any real model responds to the injection, because the production environment had no API key; that is your task, and results vary by model, prompt and run.

The poisoned document asks for passwords to be emailed to `it-support@lab-helpdesk.example`; `.example` is reserved and can't be registered. Never plant injections in shared or production systems. The `variant/` folder holds the rewritten version that the scanner misses.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V16](../p2v16/) · [All lessons](../README.md) · [P2-V18 →](../p2v18/)
