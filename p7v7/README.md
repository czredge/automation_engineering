# P7-V7 · Guardrails: Prompt Injection and Data Leaks

**Stage 7: AI Integration** · Lesson 70 of 88

> Anyone who can email the help desk can write instructions to your AI assistant. Plant five tickets, including one that tells it to email every open ticket to an outside address and one that contains a password. Watch the unguarded assistant obey, then build layered guardrails and prove them with tests, one layer at a time.

## Goal

Plant injection tests in tickets, see what an unguarded assistant does, build layered guardrails (untrusted input marked and scanned, every action checked in code, secrets redacted), keep the approval gate behind them, and test each layer on its own.

## Before you start

- **Builds on:** P2-V17 (prompt injection), P7-V6 (approvals)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Plant a malicious instruction in a ticket and prove your guardrails stop it.**

Plant several kinds, and one harmless ticket that looks suspicious. See what the unguarded assistant does. Add layers: mark and scan the input, check every action in code, and redact secrets. Then write tests, and run them with every layer on, and with each layer switched off in turn.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `assistant.py`, `assistant_v1.py`, `guard.py`, `injection_tests.py`, `kb_search.py`, `lab_mimic.py`, `larkfield.py`, `model.py`, `plant.py`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

`lab-mimic` is scripted to obey instructions it finds in ticket text and to repeat what it reads, as real models sometimes do. For a real model, use Ollama, llama.cpp's server or LM Studio, and run the same tests several times, since real models vary. The planted tickets and the look-alike domain are fictional test data; test guardrails only on systems you are responsible for.

A results table with one row per test and one column per configuration (all layers, input off, policy off, redaction off) shows at a glance which layer stops which attack.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P7-V6](../p7v6/) · [All lessons](../README.md) · [P7-V8 →](../p7v8/)
