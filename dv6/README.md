# D-V6 · Running Pipelines in Production

Module · Data Engineering Essentials · Lesson 87 of 88

*Put the orders pipeline on a schedule: no overlapping runs, retries, a history of every run, backfills, and alerts measured from the data itself. On its first run the storage is down and all three retries fail; later, a stopped schedule pages nobody, until the data gets old.*

**Video:** this lesson's video is linked from chapter D-V6 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Run the pipeline on a schedule with retries and a run history, backfill a week, and alert when the data gets stale.

## Before you start

**Builds on:** D-V3 to D-V5 (the pipeline steps), P3-V5 (timers), P6-V5 (alerting on silence)

**Before you start:** Lab folder `dv6` (see the module opener for running it with systemd and Compose). Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`image/Dockerfile`](image/Dockerfile)
- [`image/exporter.py`](image/exporter.py)
- [`image/run.py`](image/run.py)
- [`k8s/backfill.yaml`](k8s/backfill.yaml)
- [`k8s/data-alerts-values.yaml`](k8s/data-alerts-values.yaml)
- [`k8s/exporter.yaml`](k8s/exporter.yaml)
- [`k8s/namespace.yaml`](k8s/namespace.yaml)
- [`k8s/orders-pipeline.yaml`](k8s/orders-pipeline.yaml)
- [`orders-pipeline.md`](orders-pipeline.md)

## Steps

In your lab, schedule it with a systemd timer instead of a Kubernetes CronJob: the module opener maps each setting (every 15 minutes in UTC, no overlapping runs, retries, a 15-minute limit, a backfill run).

1. Build the image with the three scripts, the contract, `run.py`, and `exporter.py`. Pin it by digest in your Compose file, and give it its connection settings as an encrypted credential, as in P3-V7.
2. Deploy it on a schedule, and run it once by hand. Read the log: which steps ran, and how long it took.
3. Stop the object storage, run it again, and watch the retries. Then put the storage back, and run once more.
4. Backfill last week with one run of the image for the range of days, and note why rerunning landed days is safe. Read `analytics.pipeline_runs`.
5. Stop the schedule (`systemctl stop` on the timer), and wait for the freshness alert. If you don't run Prometheus, use the monitor from P6-V5: send it the data's age, and add a rule for "data older than 40 minutes". Follow the runbook to catch up.
6. Write down: if the report is read at 8:00 each morning, what's the latest time the pipeline can fail and still be fixed in time, and does the alert reach someone before then?

## You're done when

- [ ] The pipeline runs on its schedule, and every run is in `pipeline_runs`.
- [ ] You've seen the retries fail while the storage was down, and a run succeed after.
- [ ] Last week is backfilled, and the freshness alert fired when the schedule stopped.

## If it doesn't work

- **Every retry fails the same way.** Retrying doesn't help when a dependency is down. In the lesson's run, the object storage hadn't restarted after a reboot: restore it, then run again.
- **The video's Kubernetes details don't match your lab.** A team label on the namespace, an image pinned by digest in a manifest, and a Prometheus reload come from the Platform lab; they don't apply to a Compose lab.

## About this kit

Runs the orders pipeline from the earlier lessons (`land.py`, `checks.py`, `pipeline.py`) as a Kubernetes CronJob, with retries, backfills, run history, and alerts measured from the data.

```bash
# image: the three scripts, the contract, run.py and exporter.py, on a Python base with DuckDB, PyArrow, PyYAML and psycopg
docker build -t <registry>/orders-pipeline:1.0 image/ && docker push <registry>/orders-pipeline:1.0
# put the pushed digest in k8s/orders-pipeline.yaml, k8s/exporter.yaml and k8s/backfill.yaml

kubectl apply -f k8s/namespace.yaml
kubectl -n data create secret generic pipeline-env \
  --from-literal=SOURCE_DSN=... --from-literal=TARGET_DSN=... \
  --from-literal=S3_KEY=... --from-literal=S3_SECRET=... --from-literal=S3_ENDPOINT=...
kubectl apply -f k8s/orders-pipeline.yaml -f k8s/exporter.yaml
kubectl -n data create job first-run --from=cronjob/orders-pipeline     # run now, without waiting for the schedule
kubectl apply -f k8s/backfill.yaml                                       # rerun past days
helm upgrade prometheus <chart> -n monitoring -f <your values> -f k8s/data-alerts-values.yaml
```

| File | What it is |
|---|---|
| `image/run.py` | one run: land, check, transform; records each run in `analytics.pipeline_runs` |
| `image/exporter.py` | exposes data age, last success and last failure for Prometheus |
| `image/Dockerfile` | the image (adds the scripts and packages to a Python base) |
| `k8s/orders-pipeline.yaml` | the CronJob: every 15 minutes, UTC, no overlapping runs, 2 retries, 15-minute limit |
| `k8s/backfill.yaml` | a one-off Job for past days |
| `k8s/exporter.yaml` | the exporter Deployment, scraped by Prometheus |
| `k8s/data-alerts-values.yaml` | OrdersDataStale, OrdersPipelineFailing, OrdersPipelineExporterDown |
| `orders-pipeline.md` | the runbook the alerts link to |
| `WORKSHEET.md` | the task |

The lab cluster's admission policies need a `team` label on the namespace and images by digest; yours may differ.

These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← dv5](../dv5/) · [All lessons](../README.md) · [dv7 →](../dv7/)
