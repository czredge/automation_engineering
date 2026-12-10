# P5-V1 · Workflow Engines and Low-Code Tools

**Stage 5: Workflow Automation Platforms** · Lesson 49 of 88

> Rebuild the help desk to chat integration in n8n, a self-hosted workflow tool: a webhook, a signature check, a decision and two API calls. The first version rejects every real webhook, because JavaScript and Python write the same JSON differently. Then retries, credentials and an execution history you get for free.

## Goal

Explain what workflow platforms provide, build a workflow from trigger, code, decision and HTTP nodes, use stored credentials, verify signatures over the raw body, read the execution history, and list what the platform doesn't do for you.

## Before you start

- **Builds on:** P4-V5 (signed webhooks), P4-V9 (the integration)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Run n8n in Docker and rebuild the Stage 4 integration as a workflow.**

Run n8n, add the two credentials, and build the five nodes. Check the signature over the raw body, and send a forgery. Then make chat fail, read the executions, and list what the Python version did that the workflow doesn't.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `build_workflow.py`, `check_signature.js`, `check_signature_v1.js`, `executions.py`, `larkfield.py`, `n8n_api.py`, `new_ticket.py`, `README.md`, `register.py`, `ticket-to-chat.json`, `WORKSHEET.md`.

## Lab walkthrough

The lesson's workflow and credentials were created through n8n's API with `build_workflow.py`, so they can be rebuilt exactly; you can build the same workflow by hand in the editor, or import `ticket-to-chat.json`. Container images couldn't be downloaded in the recording lab, so n8n ran from its npm package with the same settings; the lab kit shows the usual `docker run`. 
The Code node needs `NODE_FUNCTION_ALLOW_BUILTIN=crypto` to compute the HMAC. Reading the webhook secret from the environment needs `N8N_BLOCK_ENV_ACCESS_IN_NODE=false`, which lets every Code node read every environment variable; weigh that before doing it in production.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P4-V9](../p4v9/) · [All lessons](../README.md) · [P5-V2 →](../p5v2/)
