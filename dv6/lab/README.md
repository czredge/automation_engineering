# Lab: running pipelines in production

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
