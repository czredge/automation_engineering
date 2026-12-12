# P5-V4 · Error Workflows and Alerting

Stage 5 · Workflow Automation Platforms · Lesson 52 of 88

*Break the help desk to chat workflow on purpose. The first failure tells nobody. The alert workflow added next doesn't run either, because it was never switched on. Once it does, its chat alert fails too, since chat is what's broken, so the email is what gets through. Then retry the failed runs, and find the one that can't be retried.*

**Video:** this lesson's video is linked from chapter P5-V4 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Break one step on purpose, make the workflow alert the owner, and recover the failed runs after the fix.

## Before you start

**Builds on:** P5-V1 (the workflow), P4-V5 (replay protection), P3-V5 (where failures are recorded)

**Before you start:** Lab folder `p5v4`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`build_errors.py`](build_errors.py)
- [`executions.py`](executions.py)
- [`failed.py`](failed.py)
- [`mail.py`](mail.py)
- [`n8n_api.py`](n8n_api.py)
- [`new_ticket.py`](new_ticket.py)
- [`retry.py`](retry.py)
- [`workflow-errors.json`](workflow-errors.json)

## Steps

1. Break chat for the next three calls, create an urgent ticket, and note where the failure is recorded, and who was told: 
```
curl -s -X POST localhost:8300/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 3, "status": 503}'
python new_ticket.py 'Wrapping machine stopped, line 2' urgent; sleep 9; python executions.py 1
```
2. Build the error workflow for both workflows, and activate **Workflow errors** in the editor: an inactive error workflow never runs. 
```
python build_errors.py 'Ticket to chat' 'Laptop request'
```
3. Test it twice: once with chat working (the alert should arrive in chat and email), and once with chat broken (email only): 
```
curl -s -X POST localhost:8300/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 4, "status": 503}'
python new_ticket.py 'Freezer 3 temperature rising' urgent; sleep 12; python mail.py 1
```
4. Fix chat, list the failed runs, and retry them. Check that each ticket got exactly one chat message and its link. 
```
python failed.py
python retry.py <execution id>
```
5. Retry the very first failed run, from the signature bug, and note why it fails again, and how you'd recover that ticket instead. Then write the runbook section for "Ticket to chat failed": how you'll know, what to check, how to retry, and what not to retry.

## You're done when

- [ ] A failure alerts the owner, and the alert still arrives by email when chat is the thing that's broken.
- [ ] Every retryable failed run was retried, with one message and one link per ticket.
- [ ] Your runbook says what can't be retried, and what to do instead.

## If it doesn't work

- **The workflow failed, and nobody was told.** The error workflow isn't active, or the workflow doesn't point at it. Activate it, and check the workflow's settings.
- **`retry.py` is refused.** The API key lacks the `execution:retry` scope. Create a key that has it.

## About this kit

Breaks the ticket-to-chat workflow on purpose, then makes failures alert a person and recovers the failed runs.

```bash
# break chat for the next 3 calls (lab-only endpoint), then create an urgent ticket
curl -s -X POST localhost:8300/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 3, "status": 503}'
python new_ticket.py 'Wrapping machine stopped, line 2' urgent; sleep 9; python executions.py 1    # who was told?

python build_errors.py 'Ticket to chat' 'Laptop request'   # an alert workflow, used by both
# activate 'Workflow errors' in the editor (or POST /workflows/<id>/activate): an inactive error workflow is never run
curl -s -X POST localhost:8300/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 4, "status": 503}'
python new_ticket.py 'Freezer 3 temperature rising' urgent; sleep 12; python mail.py 1

python failed.py                        # failed runs, and whether they've been retried
python retry.py <execution id>          # needs an API key with the execution:retry scope
```

| File | What it is |
|---|---|
| `build_errors.py`, `workflow-errors.json` | the alert workflow (Error Trigger → chat, continue on failure → email the owner) and the setting that points other workflows at it |
| `failed.py`, `retry.py`, `executions.py` | find failed runs and retry them through n8n's API |
| `mail.py`, `new_ticket.py`, `n8n_api.py` | helpers |
| `WORKSHEET.md` | the task |

All tickets and people are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p5v3](../p5v3/) · [All lessons](../README.md) · [p5v5 →](../p5v5/)
