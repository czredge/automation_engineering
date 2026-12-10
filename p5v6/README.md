# P5-V6 · Event-Driven Automation

Stage 5 · Workflow Automation Platforms · lesson 54 of 88

*HR announces one leaver, and three independent jobs react: disable the account, remove the groups, and open a ticket to collect the equipment. Then HR sends the same event again. Two jobs shrug it off; the third opens a duplicate ticket. Fix it, and catch a ticket to collect nothing on the way.*

**Book:** *Automation Engineering*, chapter P5-V6. The chapter explains the lesson and links to its video.

## Goal

Tell events from commands, fan one event out to a queue per job, make each job safe against duplicate events using event ids and business keys, avoid pointless work, and guard against events arriving in the wrong order.

## Before you start

- **Builds on:** P5-V5 (RabbitMQ), P3-V6 (idempotency), P3-V1 (the leaver process).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `job_assets_v1.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Make one "employee left" event trigger three cleanup workflows, each safe against duplicates.**

Fan the event out to a queue per job. Then send it twice, and find the job that isn't safe to repeat. Make it remember events and people, and skip work that has nothing to do. Then write down what happens when events arrive in the wrong order.

## Lab walkthrough

The full log is in `runs.log`. Two assets were moved to `wei.zhang` through the asset API as lab setup, so the test leaver had equipment. When you resend, make sure you publish the same event id: one "resend" in the lesson's run accidentally published a new id instead, which tests the business-key path rather than the same-event path. Test both on purpose.

The handled-events table lives next to the job in the lab; in production, put it in a shared database, so that a second copy of the job sees it too.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
