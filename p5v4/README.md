# P5-V4 · Error Workflows and Alerting

Stage 5 · Workflow Automation Platforms · lesson 52 of 88

*Break the help desk to chat workflow on purpose. The first failure tells nobody. The alert workflow added next doesn't run either, because it was never switched on. Once it does, its chat alert fails too, since chat is what's broken, so the email is what gets through. Then retry the failed runs, and find the one that can't be retried.*

**Book:** *Automation Engineering*, chapter P5-V4. The chapter explains the lesson and links to its video.

## Goal

Make workflow failures visible with an error workflow, test that the alert itself works, send alerts through a channel that isn't the one that's broken, find every failed run, retry what can be retried, and plan for what can't.

## Before you start

- **Builds on:** P5-V1 (the workflow), P4-V5 (replay protection), P3-V5 (where failures are recorded).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `failed.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Break one step on purpose, and make the workflow alert the owner and resume after the fix.**

Break a step on purpose, and see who finds out. Add an error workflow, and test that the alert really arrives, through a channel that isn't the one that's broken. Then find every failed run, retry what can be retried, and write down what can't.

## Lab walkthrough

Chat failures were injected with the lab-only faults endpoint; the full log is in `runs.log`. Check that the error workflow is active before testing, then test it twice: once with chat working (the alert should arrive in chat and email) and once with chat broken (only email). Use `failed.py`, or n8n's API, to list failed runs with their retry status before and after you retry.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
