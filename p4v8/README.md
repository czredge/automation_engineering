# P4-V8 · Testing Integrations

**Stage 4: APIs and Integration** · Lesson 47 of 88

> Test an integration that posts help desk tickets to chat, without touching either system. The first run fails on a forgotten login call; the next finds a real bug, retrying a request that can never succeed. Then contract tests check the mocks still match the real APIs.

## Goal

Replace APIs with mocks in tests, block unmocked calls, test failure paths and count calls, fix the bugs the tests find, and add contract tests so mocks don't drift from the real systems.

## Before you start

- **Builds on:** P4-V3 (the mapping), P4-V4 (retries and timeouts), P2-V5 (CI)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Write tests that run your integration against a mock API, including timeouts and errors.**

Mock both APIs, and make sure nothing real can be reached. Then test chat down, chat slow and chat refusing the message, and count the calls. Fix what the tests find. Then add contract tests, so you hear when the real systems change.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `larkfield.py`, `notify.py`, `pytest.ini`, `README.md`, `tests/`, `ticket.schema.json`, `WORKSHEET.md`.

## Lab walkthrough

Run the tests with `pytest -q`; with `responses`, any call to a URL the test didn't register raises an error, which is exactly what you want. A useful pattern is one fixture that registers the token endpoint and a recorded ticket, which each test then adds to.

Write down the expected number of calls before each failure test runs; a surprise means a retry bug.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P4-V7](../p4v7/) · [All lessons](../README.md) · [P4-V9 →](../p4v9/)
