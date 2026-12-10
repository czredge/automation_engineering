# P7-V9 · Cost, Speed and Reliability

**Stage 7: AI Integration** · Lesson 72 of 88

> Count the calls and tokens your AI step really uses, cache answers without serving stale ones, find out why a 2-second timeout took 7.5 seconds, and add a rules fallback and a circuit breaker, so tickets still route when the model is slow or down.

## Goal

Measure calls, tokens and cost per thousand tickets, keep prompts cache-friendly, cache answers with the right key, control timeouts and hidden retries, add a rules fallback and a circuit breaker, and score the fallback honestly.

## Before you start

- **Builds on:** P7-V1 (structured output), P7-V8 (the test set), P4-V4 (timeouts and retries)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Add a fallback so tickets still route by rules when the model is slow or down.**

Measure calls, tokens and time on your test set. Add a cache, with the right key. Set a timeout, and check what your client does about retries. Then add a rules fallback and a breaker. Make the model slow, then down, then bring it back, and score the fallback.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `cached_v1.py`, `fault.py`, `lab_mimic.py`, `model.py`, `one.py`, `prompt_v1.txt`, `prompt_v2.txt`, `README.md`, `rules.py`, `schema.json`, `testset.jsonl`, `triage.py`, `usage.py`, `WORKSHEET.md`.

## Lab walkthrough

`lab-mimic` answers instantly, and `fault.py` makes it slow or fail on purpose. For a real model, set `MODEL_URL` and `MODEL` and measure it the same way. The prices in the video are example numbers, not any provider's, and token counts differ between models, because each counts tokens its own way. The 7.5 seconds comes from the OpenAI Python client's default of two retries with a short backoff; other clients have other defaults, so check yours.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P7-V8](../p7v8/) · [All lessons](../README.md) · [P7-V10 →](../p7v10/)
