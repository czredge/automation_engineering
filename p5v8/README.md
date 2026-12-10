# P5-V8 · Stage 5 Project: Automate an IT Request Process

**Stage 5: Workflow Automation Platforms** · Lesson 56 of 88

> Automate access requests end to end: a form, a manager's approval by email, a signed approval on a queue, a provisioner that checks it, and an audit trail nobody can edit. Then watch it fail for real: an approval lost while n8n says Succeeded, a forged approval, a flaky directory, and a manager approving access for a disabled account.

## Goal

Design a request process that separates deciding from doing, sign approvals, provision through a checking gate, keep an append-only audit trail, give each part least privilege, break it for real, and prove every request reached an end.

## Before you start

- **Builds on:** All of Stage 5, P4-V5 (signatures), P1-V8 (least privilege)
- **Time:** about 12–18 hours
- Work inside your practice lab VM (P1-V4).

## Your project

**Automate a full access-request process: request, approval, provisioning, notification and audit trail.**

Access requests are a good choice, but any request with an approval works. Draw the design with the permissions each part has, then build the workflow, the signed approvals and the audit trail. Break it for real: a forged approval, a failing system, and a request that shouldn't be granted even if approved. Then prove it with a check. Hand in the exported workflows, the queue configuration, the code, the process diagram, the error-path evidence and a user guide.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `access-request.json`, `access_mq.py`, `audit.py`, `auditor.py`, `build_access.py`, `click.py`, `executions.py`, `forge.py`, `mail.py`, `n8n_api.py`, `note.py`, `prepare_access.js`, `provisioner.py`, `README.md`, `revoke.py`, `services.sh`, `sign_approval.js`, `signed_test.py`, `submit_access.py`, `verify.py`.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P5-V7](../p5v7/) · [All lessons](../README.md) · [P6-V1 →](../p6v1/)
