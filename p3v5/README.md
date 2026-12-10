# P3-V5 · Schedules and Triggers

**Stage 3: Automation Foundations** · Lesson 36 of 88

> Run the weekly report every Monday morning with a systemd timer, and on demand when a new export lands in a folder. The file trigger's first version sent the same report five times in one second.

## Goal

Separate the job from its trigger with a systemd service, schedule it with a timer (time zone, catch-up, random delay), trigger it from a file with a path unit, avoid trigger loops, and ask the same four questions of any scheduler.

## Before you start

- **Builds on:** P1-V3 (services and unit files), P3-V4 (the weekly report)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Run the report every Monday with a systemd timer and on demand when a file appears.**

Write the service, then a Monday timer with its time zone and catch-up after downtime. Add a file trigger, and make sure it can't loop. Read the journal after every run, so you know where to look when it fails.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `install.sh`, `README.md`, `tickets-2026-11-23.csv`, `weekly-report-import.first-try.service`, `weekly-report-import.service`, `weekly-report-inbox.path`, `weekly-report.service`, `weekly-report.timer`, `WORKSHEET.md`.

## Lab walkthrough

`systemctl list-timers` shows the next and last run of every timer; `systemctl start report.service` runs the job now; `journalctl -u report.service -n 50` shows its recent output. After changing a unit file, run `sudo systemctl daemon-reload`.

To prove the loop is fixed, drop one CSV file into the inbox and count the messages in Mailpit: there should be exactly one, and the file should be in `processed/`. The cron and Task Scheduler examples are a comparison, not runs recorded for the lesson.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P3-V4](../p3v4/) · [All lessons](../README.md) · [P3-V6 →](../p3v6/)
