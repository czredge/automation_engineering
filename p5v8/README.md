# P5-V8 · Stage 5 Project: Automate an IT Request Process

Stage 5 · Workflow Automation Platforms · Lesson 56 of 88

*Automate access requests end to end: a form, a manager's approval by email, a signed approval on a queue, a provisioner that checks it, and an audit trail nobody can edit. Then watch it fail for real: an approval lost while n8n says Succeeded, a forged approval, a flaky directory, and a manager approving access for a disabled account.*

**Video:** this lesson's video is linked from chapter P5-V8 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Automate a full access-request process: request, approval, provisioning, notification, and an audit trail, with nothing granted without a real approval.

## Before you start

**Builds on:** All of Stage 5, P4-V5 (signatures), P1-V8 (least privilege)

**Before you start:** Lab folder `p5v8`. Time: about 12–18 hours.

## Files

This folder holds:

- [`access-request.json`](access-request.json)
- [`access_mq.py`](access_mq.py)
- [`audit.py`](audit.py)
- [`auditor.py`](auditor.py)
- [`build_access.py`](build_access.py)
- [`click.py`](click.py)
- [`executions.py`](executions.py)
- [`forge.py`](forge.py)
- [`mail.py`](mail.py)
- [`n8n_api.py`](n8n_api.py)
- [`note.py`](note.py)
- [`prepare_access.js`](prepare_access.js)
- [`provisioner.py`](provisioner.py)
- [`revoke.py`](revoke.py)
- [`services.sh`](services.sh)
- [`sign_approval.js`](sign_approval.js)
- [`signed_test.py`](signed_test.py)
- [`submit_access.py`](submit_access.py)
- [`verify.py`](verify.py)

## Steps

1. Draw the design, with the permissions each part has.
2. Give n8n its own RabbitMQ user, allowed to publish to the `access` exchange and nothing else: 
```
pip install pika requests
rabbitmqctl add_user n8n '<password>'
rabbitmqctl set_permissions -p / n8n '^access$' '^access$' '^$'
```
3. Give n8n `DIRECTORY_TOKEN`, `ACCESS_APPROVAL_SECRET`, and `NODE_FUNCTION_ALLOW_BUILTIN=crypto`. Build the workflow with a short wait while testing, and start the provisioner and auditor: 
```
python build_access.py 2m
./services.sh start
```
4. Run requests that end each way: approved, rejected, and unanswered. 
```
python submit_access.py aisha.bello vpn-users "Reason"
python mail.py 1          # the approver's email; open a link with click.py
python audit.py           # the audit trail
```
5. Break it for real: a forged approval (`forge.py`), a correctly signed approval for a disabled account (`signed_test.py`), a failing directory, and an attempt to delete from the audit trail.
6. Prove it: every request reached an end, the directory agrees, and every n8n run left a trail. 
```
python verify.py
```
7. Hand in the workflow, the provisioner and the auditor, the diagram with permissions, the evidence above, a user guide, and three sentences: what stops someone who can publish to the queue from granting themselves access, and what doesn't.

## You're done when

- [ ] Nothing is granted without a verifiable approval: the forgery and the disabled account were refused and dead-lettered.
- [ ] Every request reached an end: granted, rejected, escalated, or refused.
- [ ] Deleting from the audit trail fails, and `verify.py` reports 0 problems.

## If it doesn't work

- **n8n says "Succeeded", but the approval never arrives.** The broker refused the publish: publishing to a queue by name goes through the default exchange, which the n8n user can't write to. Publish to the `access` exchange, with permission for that alone. `verify.py` cross-checks n8n's runs against the audit trail to catch this.
- **A disabled account got access.** The provisioner is the last gate: it must check the account again, whatever the approval says.

## About this kit

Access requests, end to end: a person asks for access to a group, their manager approves or rejects it, the access is granted, the person is told, and every step is written to an audit trail that can't be edited. Nothing gets granted without a real approval.

```
form ─▶ n8n workflow ─▶ email the approver ─▶ wait (approve / reject / no answer)
                │                                      │ approved: sign the approval
                ▼                                      ▼
        exchange "access" ──audit──▶ access.audit ──▶ auditor.py ──▶ audit.db (append-only)
                         ──provision──▶ access.provision ──▶ provisioner.py ──▶ directory, email
                                                         └── refused / failed ──▶ access.dead
```

### Run it

```bash
pip install pika requests                 # and Playwright for the browser helpers
# broker: a RabbitMQ user just for n8n, allowed to publish to the "access" exchange and nothing else
rabbitmqctl add_user n8n '<password>'
rabbitmqctl set_permissions -p / n8n '^access$' '^access$' '^$'
# n8n needs these environment variables: DIRECTORY_TOKEN, ACCESS_APPROVAL_SECRET (and NODE_FUNCTION_ALLOW_BUILTIN=crypto)
python build_access.py                    # creates the workflow and the RabbitMQ credential; "python build_access.py 2m" for a short wait while testing
./services.sh start                       # provisioner and auditor
python submit_access.py aisha.bello vpn-users "Reason"   # or open http://localhost:5678/form/access-request
python mail.py 1                          # the approver's email; open the Approve or Reject link (click.py)
python audit.py [request id]              # the audit trail
python verify.py                          # every request reached an end, the directory agrees, every n8n run left a trail
```

| File | What it is |
|---|---|
| `build_access.py`, `prepare_access.js`, `sign_approval.js`, `access-request.json` | the n8n workflow, as code and as exported JSON |
| `provisioner.py` | grants access: checks the signature, refuses disabled accounts, retries the directory, dead-letters what it can't do |
| `auditor.py`, `audit.py` | the only writer of `audit.db`, and a reader |
| `access_mq.py` | the exchange, queues and dead-letter setup |
| `verify.py` | end-to-end check |
| `forge.py`, `signed_test.py` | tests: an unsigned or badly signed approval; a correctly signed one for a disabled account |
| `revoke.py`, `note.py` | people's fixes, recorded in the audit trail too |
| `submit_access.py`, `click.py`, `mail.py`, `executions.py`, `n8n_api.py` | helpers |

Secrets are read from files outside the kit (`/srv/auto-lab/secrets/...` in the lab). Use your own paths; never put them in the workflow or in Git.

### What went wrong in the video (and what to check in yours)

1. **n8n said "Succeeded", the broker said no.** The n8n user could only write to the queues, but publishing to a queue by name goes through the default exchange, which it couldn't write to. The approval was lost and nothing logged it except the broker. Fix: a dedicated `access` exchange, and permission to publish to it alone. `verify.py` now cross-checks n8n's runs against the audit trail.
2. **A disabled account got access.** The manager approved a request for an account that had already been disabled. Fix: the form refuses disabled accounts, and the provisioner checks again (it's the last gate). The mistake was revoked and the revocation audited.

### Hand in

- The workflow (exported JSON or build script), the provisioner and the auditor.
- A diagram like the one above, with the permissions each part has.
- Evidence: an approved, a rejected and an unanswered request; a forged approval refused and dead-lettered; directory errors retried; an attempt to delete from the audit trail failing; `verify.py` with 0 problems.
- Three sentences: what stops someone who can publish to the queue from granting themselves access, and what doesn't.

**Judged on:** nothing granted without a verifiable approval; every request reaches an end (granted, rejected, escalated or refused); the audit trail is complete and can't be edited by the workflow; least privilege for every account. All names and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p5v7](../p5v7/) · [All lessons](../README.md) · [p6v1 →](../p6v1/)
