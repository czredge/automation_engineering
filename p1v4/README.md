# P1-V4 · Build Your Practice Lab

Stage 1 · Systems Foundations · lesson 4 of 88

*Every automation in this course needs systems to talk to, and a safe place to get things wrong. Build a free Ubuntu VM, run a fictional help desk and team chat in it with Docker Compose, snapshot it, break it, and prove you can restore it.*

**Book:** *Automation Engineering*, chapter P1-V4. The chapter explains the lesson and links to its video.

## Goal

Build an isolated virtual machine, run the lab's help desk and chat services with Docker Compose, keep their credentials out of files you share, and recover the whole lab from a snapshot.

## Before you start

- **Builds on:** P1-V1 to P1-V3.
- **Time:** about 3–4 hours, most of it installing.

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `compose.yaml`
- `make-secrets.sh`
- `smoke.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Create a VM, take a recovery snapshot, and test restoration, with the lab's help desk and chat services running in Docker Compose.**

Create the VM, install Docker, start the help desk and chat, and pass the smoke test. Then take a snapshot. Break the lab with `docker compose down -v`, restore the snapshot, and show that the ticket is back.

Record your VM settings, the snapshot name and the evidence. Every lesson from here uses this lab.

## Lab walkthrough

The lesson folder `p1v4` holds the compose file, `make-secrets.sh` and `smoke.py`; its README lists the steps in order. Run `make-secrets.sh` once, before the first `docker compose up`. If the build fails on a missing package, check the Python version in the wheel names against the image's Python, as in the lesson's run.

Good evidence is short and specific: `docker compose ps` showing both services healthy before the break, the 404 after `down -v`, and the smoke check passing after the restore, each with the time. Keep it in a notes file in your lab folder; the Stage 1 project asks for it again.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
