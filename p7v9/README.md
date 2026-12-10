# P7-V9 · Cost, Speed and Reliability

Stage 7 · AI Integration · lesson 72 of 88

*Count the calls and tokens your AI step really uses, cache answers without serving stale ones, find out why a 2-second timeout took 7.5 seconds, and add a rules fallback and a circuit breaker, so tickets still route when the model is slow or down.*

**Book:** *Automation Engineering*, chapter P7-V9. The chapter explains the lesson and links to its video.

## Goal

Measure calls, tokens and cost per thousand tickets, keep prompts cache-friendly, cache answers with the right key, control timeouts and hidden retries, add a rules fallback and a circuit breaker, and score the fallback honestly.

## Before you start

- **Builds on:** P7-V1 (structured output), P7-V8 (the test set), P4-V4 (timeouts and retries).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `fault.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Add a fallback so tickets still route by rules when the model is slow or down.**

Measure calls, tokens and time on your test set. Add a cache, with the right key. Set a timeout, and check what your client does about retries. Then add a rules fallback and a breaker. Make the model slow, then down, then bring it back, and score the fallback.

## Lab walkthrough

`lab-mimic` answers instantly, and `fault.py` makes it slow or fail on purpose. For a real model, set `MODEL_URL` and `MODEL` and measure it the same way. The prices in the video are example numbers, not any provider's, and token counts differ between models, because each counts tokens its own way. The 7.5 seconds comes from the OpenAI Python client's default of two retries with a short backoff; other clients have other defaults, so check yours.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
