# P7-V1 · Structured Output from AI Models

**Stage 7: AI Integration** · Lesson 64 of 88

> Ask a model for JSON and it will usually give you JSON. Usually isn't good enough for an automation. Classify thirty help desk tickets, watch the replies break the way real models break, then add a schema, a retry, a human fallback and server-side structured output, and see why valid still isn't the same as right.

## Goal

Connect to a local model server, validate every reply against a JSON Schema, count failures by kind, retry once with the error, send what's still wrong to a person, use server-side structured output, and tell valid answers from right ones.

## Before you start

- **Builds on:** P2-V14 (structured output), P4-V3 (JSON Schema)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Make a local model classify tickets into a fixed schema, and reject any reply that breaks it.**

Write the schema. Validate every reply, and count the failures by kind. Retry once with the error, and send what's still wrong to a person. Then try structured output, and list the answers that are valid but wrong. If you can, try it with a real local model too.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `classify.py`, `classify_v1.py`, `classify_v2.py`, `incoming.jsonl`, `lab_mimic.py`, `model.py`, `README.md`, `schema.json`, `show_reply.py`, `valid_not_right.py`, `WORKSHEET.md`.

## Lab walkthrough

`lab-mimic` is in the lab kit; start it as its README says, and point `MODEL_URL` at it. To switch to a real model, change `MODEL_URL` and `MODEL` and nothing else. Check each model's license before using it at work. Real models make these mistakes less often than the stand-in, and the rate changes from model to model, so measure yours with the same counts.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P6-V7](../p6v7/) · [All lessons](../README.md) · [P7-V2 →](../p7v2/)
