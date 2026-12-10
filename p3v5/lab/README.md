# Lab: schedules and triggers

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
