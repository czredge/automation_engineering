# P4-V5 · Webhooks and Events

Stage 4 · APIs and Integration · lesson 44 of 88

*Build a webhook receiver for a help desk. The first one believes a forged "urgent" ticket sent with curl. Add an HMAC signature check, then stop replays of real deliveries, then find out what happens to events sent while the receiver is down, and why the obvious catch-up script misses them.*

**Book:** *Automation Engineering*, chapter P4-V5. The chapter explains the lesson and links to its video.

## Goal

Compare polling and webhooks, verify HMAC signatures over the raw body, reject old and repeated deliveries, and catch up on lost events from a checkpoint.

## Before you start

- **Builds on:** P4-V1 (the help desk API), P4-V4 (paging through tickets).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `receiver_v1.py`
- `receiver_v2.py`
- `reconcile.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Receive ticket-created webhooks, verify their signatures, and reject a forged one.**

Forge an event at the naive receiver first, so you see the problem. Then verify the signature over the raw body. Reject deliveries that are old or already seen. Then stop the receiver, lose some events on purpose, and catch up from a checkpoint.

## Lab walkthrough

The receivers run with Uvicorn on port 8400, with Python 3.13; the full log is in `runs.log`. To send a forgery, copy a real delivery's body into a file and `curl` it with the `Content-Type` header and no signature, then with a signature you made up. To test replays, save a real delivery's headers and body, and send them again with `curl`.

The list of seen signatures only needs to remember each one for as long as the freshness window, five minutes here, so it stays small.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
