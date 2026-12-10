# P7-V2 · Tool Calling

**Stage 7: AI Integration** · Lesson 65 of 88

> Give a model one read-only tool, look up a ticket, and see what actually happens: an argument of the wrong type that crashes a naive loop, a bug in your own tool that the model reports as "ticket not found", and an answer that doesn't match what it looked up. Keep control in code, and trace every call.

## Goal

Describe a tool to a model, run tool calls under code control (an allowlist, argument checks, errors sent back, a round limit, a trace), find bugs through the trace, check answers against what was looked up, and keep two layers of permission.

## Before you start

- **Builds on:** P2-V16 (tool use and guardrails), P7-V1 (the model setup), P6-V2 (read-only clients)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Give the model a read-only "look up ticket" tool and trace each call it makes.**

Define the tool with a strict schema, and run it with an account that can only read. Check every call before it runs, send errors back instead of crashing, limit the rounds, and trace everything. Then ask five questions, one of them asking it to change something, and compare each answer with its trace.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `ask_v1.py`, `assistant.py`, `lab_mimic.py`, `larkfield.py`, `model.py`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

`lab-mimic` speaks the OpenAI-compatible tool-calling API and is scripted to make real mistakes, such as a string where a number is expected. For a real model, set `MODEL_URL` and `MODEL` to a local server with a model that supports tool calling. Read `trace.jsonl` with a JSON tool, one line per call, next to the final answer, for each of your five questions.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P7-V1](../p7v1/) · [All lessons](../README.md) · [P7-V3 →](../p7v3/)
