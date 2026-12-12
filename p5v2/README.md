# P5-V2 · Building a Multi-Step Workflow

Stage 5 · Workflow Automation Platforms · Lesson 50 of 88

*Build a laptop request in n8n: a form, a manager lookup, an approval email, a wait, then a ticket, a rejection or an escalation. The first approval link is broken by one character, the manager gets "Invalid token", and two minutes later the workflow reports that the manager never answered.*

**Video:** this lesson's video is linked from chapter P5-V2 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Build a laptop-request workflow with a manager approval step, and test every ending.

## Before you start

**Builds on:** P5-V1 (n8n), P3-V1 (mapping a process)

**Before you start:** Lab folder `p5v2`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`build_laptop.py`](build_laptop.py)
- [`click.py`](click.py)
- [`executions.py`](executions.py)
- [`laptop-request.json`](laptop-request.json)
- [`mail.py`](mail.py)
- [`managers.js`](managers.js)
- [`n8n_api.py`](n8n_api.py)
- [`submit_form.py`](submit_form.py)

## Steps

1. Draw the process first: the trigger, the steps, the approval, and all three ways it can end.
2. Build it with a short wait while testing: two minutes, not three days. Set the real limit before anyone uses it. 
```
python build_laptop.py 2m
```
3. Submit a request, read the manager's email, and click the link: 
```
python submit_form.py aisha.bello 'Standard 14in' 'Battery lasts 40 minutes'
python mail.py 1
python click.py "<approve link>"
python executions.py 3
```
4. Run all three endings for real: approve one request, reject another, and let a third time out. Check the ticket and the emails for each.
5. Click the same approve link twice, and note what happens the second time.
6. Anyone with the link can approve. Write down who might see it, and two ways to make the approval prove who clicked. Then change what the manager sees after clicking to a plain sentence.

## You're done when

- [ ] Approve gives a ticket, reject gives a rejection email, and no answer gives an escalation.
- [ ] Clicking a link twice doesn't act twice.
- [ ] You've written who should really be allowed to approve, and how the approval would prove it.

## If it doesn't work

- **The click returns 401, and the escalation then says the manager didn't answer.** The link added `?decision=…` to n8n's resume URL, which already has `?signature=…`. Add the decision with `&`. This is the mistake in the lesson's run.
- **The manager lookup fails.** n8n can't call the lab directory. Check `DIRECTORY_TOKEN` is in n8n's environment.

## About this kit

A laptop request with a manager's approval, in n8n: a form, a manager lookup, an approval email, a wait, then a ticket, a rejection, or an escalation if nobody answers.

```bash
# n8n needs DIRECTORY_TOKEN in its environment (the Code node calls the lab directory), plus an SMTP credential for Mailpit (localhost:1025, no TLS)
python build_laptop.py 2m          # manager has 2 minutes in the lab (3d in real life)
python submit_form.py aisha.bello 'Standard 14in' 'Battery lasts 40 minutes'     # or open http://localhost:5678/form/laptop-request
python mail.py 1                   # the manager's email, from Mailpit (web view: http://localhost:8025)
python click.py "<approve link>"   # what the manager sees when they click
python executions.py 3
```

| File | What it is |
|---|---|
| `laptop-request.json` | the workflow (import in the editor); credentials referenced, not included |
| `build_laptop.py` | creates it through n8n's API; the argument is how long the manager has (`2m`, `3d`) |
| `managers.js` | the Code node: looks up the requester in the directory and finds their department's manager |
| `submit_form.py`, `click.py` | fill in the form and click links in a real browser (Playwright) |
| `mail.py` | reads the lab mailbox |
| `WORKSHEET.md` | the task |

All people and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p5v1](../p5v1/) · [All lessons](../README.md) · [p5v3 →](../p5v3/)
