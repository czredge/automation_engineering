# P6-V4 · Deploying Automations in Containers

Stage 6 · Operating Automation Safely · lesson 60 of 88

*Two queue workers ran as background processes, so every restart meant starting them by hand. Package them as one image, run them with Docker Compose, and hit the real problems: a secret the container can't read, and an audit trail that vanished on a redeploy. Then prove they recover from a broker outage and a Docker restart on their own.*

**Book:** *Automation Engineering*, chapter P6-V4. The chapter explains the lesson and links to its video.

## Goal

Package automations as an image with pinned dependencies and a non-root user, take configuration from the environment and secrets from files, keep data on volumes, define what "healthy" means for a worker, and prove recovery from dependency outages and restarts.

## Before you start

- **Builds on:** P2-V4 (containers), P5-V8 (the access workers), P3-V7 (secrets).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Package the integration and its worker as containers with health checks.**

First list what they need, including what "healthy" really means. Then write a Dockerfile with pinned dependencies and a user that isn't root, and a Compose file with configuration from the environment, secrets as files, a volume and a restart policy. Then prove it: recreate them, take a dependency away, restart Docker, and run a request end to end.

## Lab walkthrough

The full log is in `runs.log`. The lab can't reach Docker Hub, so its `ubuntu:24.04` base was built locally with `debootstrap`; with internet access, `docker pull ubuntu:24.04` or a slim Python image does the same job.

`docker compose ps` shows each service's health; `docker inspect --format '{{json .State.Health}}'` shows the last health check results. Recreate the containers with `docker compose up -d --force-recreate` and check that the audit trail still has every row.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
