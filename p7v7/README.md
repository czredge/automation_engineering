# P7-V7 · Guardrails: Prompt Injection and Data Leaks

Stage 7 · AI Integration · lesson 70 of 88

*Anyone who can email the help desk can write instructions to your AI assistant. Plant five tickets, including one that tells it to email every open ticket to an outside address and one that contains a password. Watch the unguarded assistant obey, then build layered guardrails and prove them with tests, one layer at a time.*

**Book:** *Automation Engineering*, chapter P7-V7. The chapter explains the lesson and links to its video.

## Goal

Plant injection tests in tickets, see what an unguarded assistant does, build layered guardrails (untrusted input marked and scanned, every action checked in code, secrets redacted), keep the approval gate behind them, and test each layer on its own.

## Before you start

- **Builds on:** P2-V17 (prompt injection), P7-V6 (approvals).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Plant a malicious instruction in a ticket and prove your guardrails stop it.**

Plant several kinds, and one harmless ticket that looks suspicious. See what the unguarded assistant does. Add layers: mark and scan the input, check every action in code, and redact secrets. Then write tests, and run them with every layer on, and with each layer switched off in turn.

## Lab walkthrough

`lab-mimic` is scripted to obey instructions it finds in ticket text and to repeat what it reads, as real models sometimes do. For a real model, use Ollama, llama.cpp's server or LM Studio, and run the same tests several times, since real models vary. The planted tickets and the look-alike domain are fictional test data; test guardrails only on systems you are responsible for.

A results table with one row per test and one column per configuration (all layers, input off, policy off, redaction off) shows at a glance which layer stops which attack.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
