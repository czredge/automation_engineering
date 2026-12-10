# P6-V4 · Deploying Automations in Containers

**Stage 6: Operating Automation Safely** · Lesson 60 of 88

> Two queue workers ran as background processes, so every restart meant starting them by hand. Package them as one image, run them with Docker Compose, and hit the real problems: a secret the container can't read, and an audit trail that vanished on a redeploy. Then prove they recover from a broker outage and a Docker restart on their own.

## Goal

Package automations as an image with pinned dependencies and a non-root user, take configuration from the environment and secrets from files, keep data on volumes, define what "healthy" means for a worker, and prove recovery from dependency outages and restarts.

## Before you start

- **Builds on:** P2-V4 (containers), P5-V8 (the access workers), P3-V7 (secrets)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Package the integration and its worker as containers with health checks.**

First list what they need, including what "healthy" really means. Then write a Dockerfile with pinned dependencies and a user that isn't root, and a Compose file with configuration from the environment, secrets as files, a volume and a restart policy. Then prove it: recreate them, take a dependency away, restart Docker, and run a request end to end.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `app/`, `compose.yaml`, `note.py`, `README.md`, `verify.py`, `WORKSHEET.md`.

## Lab walkthrough

The lab can't reach Docker Hub, so its `ubuntu:24.04` base was built locally with `debootstrap`; with internet access, `docker pull ubuntu:24.04` or a slim Python image does the same job.

`docker compose ps` shows each service's health; `docker inspect --format '{{json .State.Health}}'` shows the last health check results. Recreate the containers with `docker compose up -d --force-recreate` and check that the audit trail still has every row.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P6-V3](../p6v3/) · [All lessons](../README.md) · [P6-V5 →](../p6v5/)
