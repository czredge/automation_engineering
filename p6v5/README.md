# P6-V5 · Monitoring Automations

Stage 6 · Operating Automation Safely · Lesson 61 of 88

*No alert had fired all day, and three offboarding jobs had been dead for hours. Build a small monitor that knows what "working" means for each automation: work waiting with nobody taking it, dead letters growing, failed runs, and jobs that didn't check in. Then fix what it finds, for real.*

**Video:** this lesson's video is linked from chapter P6-V5 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Build a dashboard, and an alert that fires when the automation stops running, not just when it fails.

## Before you start

**Builds on:** P6-V4 (health), P5-V5 (queues and dead letters), P5-V4 (error workflows)

**Before you start:** Lab folder `p6v5`. Time: about 3 hours.

## Files

This folder holds:

- [`Dockerfile`](Dockerfile)
- [`WORKSHEET.md`](WORKSHEET.md)
- [`compose.yaml`](compose.yaml)
- [`hr_events.py`](hr_events.py)
- [`job_assets.py`](job_assets.py)
- [`monitor.py`](monitor.py)
- [`onboarding-heartbeat.conf`](onboarding-heartbeat.conf)
- [`replay_dead.py`](replay_dead.py)
- [`report.py`](report.py)
- [`requirements.txt`](requirements.txt)
- [`rules.yaml`](rules.yaml)

## Steps

1. For each automation, write down what "working" means in numbers: work waiting, someone taking it, runs succeeding, and how often it should run. Put it in `rules.yaml`.
2. Give the monitor a read-only broker login (the `monitoring` tag, access to the vhost with no rights), then build and start it: 
```
rabbitmqctl add_user monitor '<password>' && rabbitmqctl set_user_tags monitor monitoring
rabbitmqctl set_permissions -p / monitor '^$' '^$' '^$'
docker build -t localhost:5000/automation-monitor:1.2 . && docker compose up -d
```
3. Open the dashboard on `localhost:8700`. Alerts go to `it-ops` by email and to the `it-ops` chat channel. Fix what the monitor finds on day one.
4. Add the heartbeat to the onboarding service (`onboarding-heartbeat.conf` is a systemd drop-in), so a scheduled job that doesn't run is noticed.
5. Test each rule by breaking exactly what it watches: stop a consumer, dead-letter a message, fail an n8n run, and skip a scheduled run (stop its timer). Each should give one alert when it starts, and one when you fix it.
6. Prove the silence alert: stop a worker that has nothing to do, and show the alert arrives anyway. Start it, and show it resolves.

## You're done when

- [ ] Your rules say what "working" means for every automation, and the monitor keeps the history.
- [ ] Failures and silence both alert, once when they start and once when they end.
- [ ] You have the alert and resolve messages for an idle worker you stopped.

## If it doesn't work

- **The monitoring login sees "Not Found".** It needs access to the vhost, even with no rights: `set_permissions` with `'^$'` three times, as above.
- **A job stopped hours ago and no error alert fired.** Nothing was left running to report an error. That's what the silence rules are for: no consumer, no heartbeat.
- **Alert times and dashboard times differ.** The emails use the machine's local time; the dashboard uses UTC.

## About this kit

A small monitor that knows what "working" means for each automation, alerts when something fails **and when something goes quiet**, and shows a dashboard.

```bash
# a read-only monitoring login for the broker: the "monitoring" tag, and access to the vhost with no rights at all
rabbitmqctl add_user monitor '<password>' && rabbitmqctl set_user_tags monitor monitoring
rabbitmqctl set_permissions -p / monitor '^$' '^$' '^$'
docker build -t localhost:5000/automation-monitor:1.2 . && docker compose up -d
# open http://localhost:8700/ ; alerts go to it-ops by email and to the it-ops chat channel
```

| File | What it is |
|---|---|
| `rules.yaml` | what to watch: queues and who owns them, dead-letter queues, workflows, heartbeats |
| `monitor.py` | collects every 30 s, keeps history, alerts once when a problem starts and once when it ends, serves the dashboard |
| `onboarding-heartbeat.conf` | systemd drop-in: the onboarding service tells the monitor it ran, and whether it worked |
| `hr_events.py`, `job_assets.py`, `replay_dead.py` | the offboarding jobs: a bad event is parked in `cleanup.dead` with the reason, instead of crashing the job; replay it after the fix |
| `report.py` | onboarding's report: a disabled account is "skipped", not "unfinished" |

### What the monitor found on day one (real)

- All three offboarding jobs had stopped hours earlier: the assets job crashed on one event, and the other two died when the broker restarted. No error alert ever fired, because nothing was left running to report an error.
- The assets job crashed on `mary-kate.obrien`: the asset API (our own) rejected hyphens in usernames with a 422, and the job didn't check the answer.
- The first onboarding heartbeat reported `failed`: the report counted a disabled leaver as an unfinished hire.

And while setting up: the monitoring login saw "Not Found" until it had access to the vhost (with no rights).

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p6v4](../p6v4/) · [All lessons](../README.md) · [p6v6 →](../p6v6/)
