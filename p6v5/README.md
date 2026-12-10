# P6-V5 · Monitoring Automations

Stage 6 · Operating Automation Safely · lesson 61 of 88

*No alert had fired all day, and three offboarding jobs had been dead for hours. Build a small monitor that knows what "working" means for each automation: work waiting with nobody taking it, dead letters growing, failed runs, and jobs that didn't check in. Then fix what it finds, for real.*

**Book:** *Automation Engineering*, chapter P6-V5. The chapter explains the lesson and links to its video.

## Goal

Define "working" in numbers for each kind of automation, alert on silence as well as failure, collect metrics with least-privilege access, alert once when a problem starts and once when it ends, use heartbeats for scheduled jobs, and fix what the monitor finds.

## Before you start

- **Builds on:** P6-V4 (health), P5-V5 (queues and dead letters), P5-V4 (error workflows).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Build a dashboard and an alert that fires when the automation stops running, not just when it fails.**

Write down what "working" means for each automation, collect it on a schedule, and keep the history. Alert on failures and on silence (no consumer, no heartbeat), once when it starts and once when it ends. Then prove it: stop a worker that has nothing to do, and make sure someone hears about it.

## Lab walkthrough

The full log is in `runs.log`. Times in the alert emails are in the lab machine's local time; the dashboard uses UTC. The offboarding jobs still run as plain background processes in the lesson; giving them containers and a restart policy, as in P6-V4, is the obvious next step.

Test each rule by breaking exactly what it watches: stop a consumer, dead-letter a message, fail an n8n run, and skip a scheduled run (stop its timer). Each should produce one alert when it starts and one when you fix it.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
