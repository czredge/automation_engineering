# P4-V8 · Testing Integrations

Stage 4 · APIs and Integration · lesson 47 of 88

*Test an integration that posts help desk tickets to chat, without touching either system. The first run fails on a forgotten login call; the next finds a real bug, retrying a request that can never succeed. Then contract tests check the mocks still match the real APIs.*

**Book:** *Automation Engineering*, chapter P4-V8. The chapter explains the lesson and links to its video.

## Goal

Replace APIs with mocks in tests, block unmocked calls, test failure paths and count calls, fix the bugs the tests find, and add contract tests so mocks don't drift from the real systems.

## Before you start

- **Builds on:** P4-V3 (the mapping), P4-V4 (retries and timeouts), P2-V5 (CI).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `notify.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Write tests that run your integration against a mock API, including timeouts and errors.**

Mock both APIs, and make sure nothing real can be reached. Then test chat down, chat slow and chat refusing the message, and count the calls. Fix what the tests find. Then add contract tests, so you hear when the real systems change.

## Lab walkthrough

The full log is in `runs.log`. Run the tests with `pytest -q`; with `responses`, any call to a URL the test didn't register raises an error, which is exactly what you want. A useful pattern is one fixture that registers the token endpoint and a recorded ticket, which each test then adds to.

Write down the expected number of calls before each failure test runs; a surprise means a retry bug.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
