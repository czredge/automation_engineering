# Lab: monitoring automations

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

## What the monitor found on day one (real)

- All three offboarding jobs had stopped hours earlier: the assets job crashed on one event, and the other two died when the broker restarted. No error alert ever fired, because nothing was left running to report an error.
- The assets job crashed on `mary-kate.obrien`: the asset API (our own) rejected hyphens in usernames with a 422, and the job didn't check the answer.
- The first onboarding heartbeat reported `failed`: the report counted a disabled leaver as an unfinished hire.

And while setting up: the monitoring login saw "Not Found" until it had access to the vhost (with no rights).
