# P5-V2 · Building a Multi-Step Workflow

Stage 5 · Workflow Automation Platforms · lesson 50 of 88

*Build a laptop request in n8n: a form, a manager lookup, an approval email, a wait, then a ticket, a rejection or an escalation. The first approval link is broken by one character, the manager gets "Invalid token", and two minutes later the workflow reports that the manager never answered.*

**Book:** *Automation Engineering*, chapter P5-V2. The chapter explains the lesson and links to its video.

## Goal

Draw a process with every ending, build a workflow with a form trigger, a lookup, an approval email and a wait, branch three ways, test every branch including "no answer", and decide who should really be allowed to approve.

## Before you start

- **Builds on:** P5-V1 (n8n), P3-V1 (mapping a process).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `submit_form.py`
- `click.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Build a laptop-request workflow with a manager approval step.**

Draw the process with all three endings, then build it: form, lookup, email, wait and switch. Run every ending for real, including no answer. Then click a link twice, and decide who should really be allowed to approve.

## Lab walkthrough

The form was filled in and the links clicked in a real browser, driven by Playwright (`submit_form.py` and `click.py`), so the runs can be repeated. The full log is in `runs.log`. Use a short wait limit, such as two minutes, while testing, so the "no answer" branch doesn't take days; set the real limit before anyone uses it.

The department-to-manager table lives in the Code node to keep the lab small; in practice it comes from the directory or the HR system.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
