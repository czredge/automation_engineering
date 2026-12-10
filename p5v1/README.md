# P5-V1 · Workflow Engines and Low-Code Tools

Stage 5 · Workflow Automation Platforms · lesson 49 of 88

*Rebuild the help desk to chat integration in n8n, a self-hosted workflow tool: a webhook, a signature check, a decision and two API calls. The first version rejects every real webhook, because JavaScript and Python write the same JSON differently. Then retries, credentials and an execution history you get for free.*

**Book:** *Automation Engineering*, chapter P5-V1. The chapter explains the lesson and links to its video.

## Goal

Explain what workflow platforms provide, build a workflow from trigger, code, decision and HTTP nodes, use stored credentials, verify signatures over the raw body, read the execution history, and list what the platform doesn't do for you.

## Before you start

- **Builds on:** P4-V5 (signed webhooks), P4-V9 (the integration).
- **Time:** about 3 hours.
- **Needs:** includes `ticket-to-chat.json` and `build_workflow.py`.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `build_workflow.py`
- `ticket-to-chat.json`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Run n8n in Docker and rebuild the Stage 4 integration as a workflow.**

Run n8n, add the two credentials, and build the five nodes. Check the signature over the raw body, and send a forgery. Then make chat fail, read the executions, and list what the Python version did that the workflow doesn't.

## Lab walkthrough

The lesson's workflow and credentials were created through n8n's API with `build_workflow.py`, so they can be rebuilt exactly; you can build the same workflow by hand in the editor, or import `ticket-to-chat.json`. Container images couldn't be downloaded in the recording lab, so n8n ran from its npm package with the same settings; the lab kit shows the usual `docker run`. The full log is in `runs.log`.

The Code node needs `NODE_FUNCTION_ALLOW_BUILTIN=crypto` to compute the HMAC. Reading the webhook secret from the environment needs `N8N_BLOCK_ENV_ACCESS_IN_NODE=false`, which lets every Code node read every environment variable; weigh that before doing it in production.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
