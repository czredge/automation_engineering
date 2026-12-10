# P5-V6 · Event-Driven Automation

**Stage 5: Workflow Automation Platforms** · Lesson 54 of 88

> HR announces one leaver, and three independent jobs react: disable the account, remove the groups, and open a ticket to collect the equipment. Then HR sends the same event again. Two jobs shrug it off; the third opens a duplicate ticket. Fix it, and catch a ticket to collect nothing on the way.

## Goal

Tell events from commands, fan one event out to a queue per job, make each job safe against duplicate events using event ids and business keys, avoid pointless work, and guard against events arriving in the wrong order.

## Before you start

- **Builds on:** P5-V5 (RabbitMQ), P3-V6 (idempotency), P3-V1 (the leaver process)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Make one "employee left" event trigger three cleanup workflows, each safe against duplicates.**

Fan the event out to a queue per job. Then send it twice, and find the job that isn't safe to repeat. Make it remember events and people, and skip work that has nothing to do. Then write down what happens when events arrive in the wrong order.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `dir_client.py`, `hr_events.py`, `job_account.py`, `job_assets.py`, `job_assets_v1.py`, `job_groups.py`, `jobs.sh`, `larkfield.py`, `publish_left.py`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

Two assets were moved to `wei.zhang` through the asset API as lab setup, so the test leaver had equipment. When you resend, make sure you publish the same event id: one "resend" in the lesson's run accidentally published a new id instead, which tests the business-key path rather than the same-event path. Test both on purpose.

The handled-events table lives next to the job in the lab; in production, put it in a shared database, so that a second copy of the job sees it too.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P5-V5](../p5v5/) · [All lessons](../README.md) · [P5-V7 →](../p5v7/)
