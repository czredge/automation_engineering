# P3-V5 · Schedules and Triggers

Stage 3 · Automation Foundations · Lesson 36 of 88

*Run the weekly report every Monday morning with a systemd timer, and on demand when a new export lands in a folder. The file trigger's first version sent the same report five times in one second.*

**Video:** this lesson's video is linked from chapter P3-V5 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Run the report every Monday with a systemd timer, and on demand when a file appears.

## Before you start

**Builds on:** P1-V3 (services and unit files), P3-V4 (the weekly report)

**Before you start:** Lab folder `p3v5`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`install.sh`](install.sh)
- [`tickets-2026-11-23.csv`](tickets-2026-11-23.csv)
- [`weekly-report-import.first-try.service`](weekly-report-import.first-try.service)
- [`weekly-report-import.service`](weekly-report-import.service)
- [`weekly-report-inbox.path`](weekly-report-inbox.path)
- [`weekly-report.service`](weekly-report.service)
- [`weekly-report.timer`](weekly-report.timer)

## Steps

1. Install the units, and check when the timer runs next. Check the calendar expression too. 
```
sudo ./install.sh     # user 'reports', /opt/weekly-report, /srv/reports/{inbox,processed}
systemctl list-timers weekly-report.timer
systemd-analyze calendar 'Mon *-*-* 07:00:00 America/New_York'
```
2. Run the job by hand, and read the journal: did it send, and why or why not? 
```
sudo systemctl start weekly-report.service
journalctl -u weekly-report.service -n 50
```
3. Install the first-try import service (`weekly-report-import.first-try.service`), drop an export into the inbox, and count the emails in Mailpit. Explain what happened. 
```
cp tickets-2026-11-23.csv /srv/reports/inbox/
```
4. Install the fixed `weekly-report-import.service`, run `sudo systemctl daemon-reload`, and drop one file again. There should be exactly one email, and the file should be in `/srv/reports/processed/`.
5. Write down what `Persistent=true` does if the machine is off on Monday at 07:00, and how you'd get the same with cron (`0 7 * * 1`) and with Windows Task Scheduler.

## You're done when

- [ ] `list-timers` shows the next Monday run, in New York time.
- [ ] One file in the inbox gives exactly one email, and the file ends up in `processed/`.
- [ ] You can say where to look when a run fails: `list-timers` and the journal.

## If it doesn't work

- **Several identical reports arrive, then the import stops.** The first-try service leaves the file in the inbox, so the path unit starts it again after every run, until systemd's start limit stops it. Use the fixed service, which moves the file.
- **Your change to a unit file doesn't apply.** Run `sudo systemctl daemon-reload` after every edit.
- **The manual run sends nothing.** The report's guard refuses an empty week. That's expected for the week before; the journal says so.

## About this kit

Runs the weekly report (from the previous lesson) on a schedule with a systemd timer, and on demand when a new ticket export lands in an inbox folder, with a systemd path unit. Needs a Linux machine with systemd (the lab VM).

```bash
sudo ./install.sh                                  # user 'reports', /opt/weekly-report, /srv/reports/{inbox,processed}, units enabled
systemctl list-timers weekly-report.timer          # when it runs next
systemd-analyze calendar 'Mon *-*-* 07:00:00 America/New_York'
sudo systemctl start weekly-report.service         # run it now
journalctl -u weekly-report.service                # what happened
cp tickets-2026-11-23.csv /srv/reports/inbox/      # trigger the import + report
```

| File | What it is |
|---|---|
| `weekly-report.service` | runs the report once, as the `reports` user |
| `weekly-report.timer` | every Monday 07:00 New York time, catches up after downtime, up to 5 minutes random delay |
| `weekly-report-inbox.path` | starts the import when a `.csv` appears in the inbox |
| `weekly-report-import.first-try.service` | the first version: leaves the file in the inbox, so it loops |
| `weekly-report-import.service` | the fixed version: moves the file to `processed/` |
| `install.sh` | installs everything |
| `WORKSHEET.md` | the task |

The same schedule elsewhere: cron `0 7 * * 1` (machine's time zone, no catch-up); Windows Task Scheduler: a weekly trigger, Monday 07:00, with "Run task as soon as possible after a scheduled start is missed".

These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p3v4](../p3v4/) · [All lessons](../README.md) · [p3v6 →](../p3v6/)
