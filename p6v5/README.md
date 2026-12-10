# P6-V5 · Monitoring Automations

**Stage 6: Operating Automation Safely** · Lesson 61 of 88

> No alert had fired all day, and three offboarding jobs had been dead for hours. Build a small monitor that knows what "working" means for each automation: work waiting with nobody taking it, dead letters growing, failed runs, and jobs that didn't check in. Then fix what it finds, for real.

## Goal

Define "working" in numbers for each kind of automation, alert on silence as well as failure, collect metrics with least-privilege access, alert once when a problem starts and once when it ends, use heartbeats for scheduled jobs, and fix what the monitor finds.

## Before you start

- **Builds on:** P6-V4 (health), P5-V5 (queues and dead letters), P5-V4 (error workflows)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Build a dashboard and an alert that fires when the automation stops running, not just when it fails.**

Write down what "working" means for each automation, collect it on a schedule, and keep the history. Alert on failures and on silence (no consumer, no heartbeat), once when it starts and once when it ends. Then prove it: stop a worker that has nothing to do, and make sure someone hears about it.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `compose.yaml`, `Dockerfile`, `hr_events.py`, `job_assets.py`, `monitor.py`, `onboarding-heartbeat.conf`, `README.md`, `replay_dead.py`, `report.py`, `requirements.txt`, `rules.yaml`, `WORKSHEET.md`.

## Lab walkthrough

Times in the alert emails are in the lab machine's local time; the dashboard uses UTC. The offboarding jobs still run as plain background processes in the lesson; giving them containers and a restart policy, as in P6-V4, is the obvious next step.

Test each rule by breaking exactly what it watches: stop a consumer, dead-letter a message, fail an n8n run, and skip a scheduled run (stop its timer). Each should produce one alert when it starts and one when you fix it.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P6-V4](../p6v4/) · [All lessons](../README.md) · [P6-V6 →](../p6v6/)
