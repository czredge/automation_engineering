# P4-V6 · Building Your Own API with FastAPI

Stage 4 · APIs and Integration · lesson 45 of 88

*Build a small API that tells other automations who has an asset. The first version answers "null" with a 200 for assets that don't exist, and hands over the whole register to one crafted query. The second validates input, returns honest errors, uses SQL parameters, checks API keys and documents itself.*

**Book:** *Automation Engineering*, chapter P4-V6. The chapter explains the lesson and links to its video.

## Goal

Put an API in front of shared data, build endpoints with FastAPI, prevent SQL injection with parameters, validate input with patterns, return honest status codes, give each caller its own key and permissions, and serve useful documentation.

## Before you start

- **Builds on:** P1-V9 (APIs and SQL), P4-V1 (status codes).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `assets_v1.py`
- `assets_api.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Build a small API that other automations can call to look up fictional asset owners.**

Start with the simple version and break it: an unknown asset, and the injection. Then fix it with parameters, input patterns and honest status codes. Give each caller its own key, keep reading and writing separate, and check that the docs make sense to a stranger.

## Lab walkthrough

The full log is in `runs.log`. Run the API with Uvicorn, and use `curl -i` so you see status codes as well as bodies. Test the matrix of callers and actions: no key, the bot reading, the bot writing, and onboarding writing, and check that each gets the status the lesson shows.

To judge the docs, ask someone who hasn't seen the code to make one successful call using only the `/docs` page. Every question they ask is a missing description.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
