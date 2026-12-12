# P6-V4 · Deploying Automations in Containers

Stage 6 · Operating Automation Safely · Lesson 60 of 88

*Two queue workers ran as background processes, so every restart meant starting them by hand. Package them as one image, run them with Docker Compose, and hit the real problems: a secret the container can't read, and an audit trail that vanished on a redeploy. Then prove they recover from a broker outage and a Docker restart on their own.*

**Video:** this lesson's video is linked from chapter P6-V4 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Package the access-request workers as containers with health checks, and prove they recover.

## Before you start

**Builds on:** P2-V4 (containers), P5-V8 (the access workers), P3-V7 (secrets)

**Before you start:** Lab folder `p6v4`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`app/Dockerfile`](app/Dockerfile)
- [`app/access_mq.py`](app/access_mq.py)
- [`app/auditor.py`](app/auditor.py)
- [`app/health.py`](app/health.py)
- [`app/provisioner.py`](app/provisioner.py)
- [`app/requirements.txt`](app/requirements.txt)
- [`compose.yaml`](compose.yaml)
- [`note.py`](note.py)
- [`verify.py`](verify.py)

## Steps

1. List what the workers need: dependencies, configuration, secrets, data that must survive, and what "healthy" means for each.
2. Build the image from pinned wheels, so nothing is downloaded at build time: 
```
cd app
pip download --only-binary=:all: --python-version 3.12 --platform manylinux2014_x86_64 \
  --implementation cp -d wheels -r requirements.txt
docker build -t localhost:5000/access-workers:1.0 .
```
3. Start both services, and check they're healthy, and what the last health checks said: 
```
cd .. && docker compose up -d && docker compose ps
docker inspect access-provisioner-1 --format '{{json .State.Health.Log}}'
```
4. Prove it: recreate the containers and show the audit trail still has every row; stop the broker and show the workers recover on their own; restart Docker and show they come back. 
```
docker compose up -d --force-recreate
```
5. Run a request end to end, then `python verify.py`.

## You're done when

- [ ] The image has pinned dependencies and a non-root user, and both services report healthy.
- [ ] Configuration comes from the environment, secrets are files, and the audit trail is on a volume.
- [ ] After a recreate, a broker outage, and a Docker restart, a request works end to end and `verify.py` passes.

## If it doesn't work

- **The provisioner crash-loops with `PermissionError` on its secret.** The file is readable by root only, and the container runs as uid 10001. Give it a group with the container's gid, and mode 640.
- **An audit trail is gone after `--force-recreate`.** The database was inside the container. Put it on a volume; record the gap with `note.py`.
- **`docker build` can't pull `ubuntu:24.04`.** You need internet access for the base image. The recording lab built it locally instead; `docker pull ubuntu:24.04`, or a slim Python image, does the same.

## About this kit

The access-request workers (provisioner and auditor) from the stage 5 project, packaged as one image and run as two services with Docker Compose.

```bash
cd app
pip download --only-binary=:all: --python-version 3.12 --platform manylinux2014_x86_64 --implementation cp -d wheels -r requirements.txt
docker build -t localhost:5000/access-workers:1.0 .          # installs only from ./wheels: no internet needed at build time
cd .. && docker compose up -d && docker compose ps            # both should say (healthy)
docker inspect access-provisioner-1 --format '{{json .State.Health.Log}}'
```

What's in it:
- **Config from the environment**, secrets as files (`/run/secrets/...`), defaults for running outside a container.
- **A non-root user** (uid and gid 10001). The host's secret files are readable by a group with the same gid, and nobody else.
- **A health check that means something**: the worker touches a heartbeat file only while its broker connection works; `health.py` fails if it's older than 30 seconds.
- **`restart: unless-stopped`**: the workers come back after a crash, a broker outage, or the Docker daemon restarting.
- **The audit trail on a volume** (`/srv/auto-lab/data/access-audit`), not inside the container.

### What went wrong in the video

1. The provisioner crash-looped: `PermissionError` on its secret. The files were readable by root only, and the container runs as uid 10001. Fix: a group with the container's gid, mode 640.
2. The auditor wrote its database inside the container. A routine `--force-recreate` deleted request AR-65's trail. `verify.py` caught it; the gap is recorded with `note.py`, and the database now lives on a volume.
3. `verify.py` (now aware of leavers) also found a disabled account with VPN access: onboarding had been giving groups back to disabled accounts. Onboarding now skips them.

The lab can't reach Docker Hub, so its `ubuntu:24.04` was built locally with debootstrap. Elsewhere, `docker pull ubuntu:24.04` gives you the same thing.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p6v3](../p6v3/) · [All lessons](../README.md) · [p6v5 →](../p6v5/)
