# P3-V5 · Schedules and Triggers

Stage 3 · Automation Foundations · lesson 36 of 88

*Run the weekly report every Monday morning with a systemd timer, and on demand when a new export lands in a folder. The file trigger's first version sent the same report five times in one second.*

**Book:** *Automation Engineering*, chapter P3-V5. The chapter explains the lesson and links to its video.

## Goal

Separate the job from its trigger with a systemd service, schedule it with a timer (time zone, catch-up, random delay), trigger it from a file with a path unit, avoid trigger loops, and ask the same four questions of any scheduler.

## Before you start

- **Builds on:** P1-V3 (services and unit files), P3-V4 (the weekly report).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Run the report every Monday with a systemd timer and on demand when a file appears.**

Write the service, then a Monday timer with its time zone and catch-up after downtime. Add a file trigger, and make sure it can't loop. Read the journal after every run, so you know where to look when it fails.

## Lab walkthrough

The full log is in `runs.log`. `systemctl list-timers` shows the next and last run of every timer; `systemctl start report.service` runs the job now; `journalctl -u report.service -n 50` shows its recent output. After changing a unit file, run `sudo systemctl daemon-reload`.

To prove the loop is fixed, drop one CSV file into the inbox and count the messages in Mailpit: there should be exactly one, and the file should be in `processed/`. The cron and Task Scheduler examples are a comparison, not runs recorded for the lesson.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
