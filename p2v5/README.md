# P2-V5 · CI/CD

Stage 2 · Automation and AI · lesson 17 of 88

*Catch broken configurations before they reach a server. Set up a GitHub Actions pipeline that checks every change automatically and blocks the merge until it passes.*

**Book:** *Automation Engineering*, chapter P2-V5. The chapter explains the lesson and links to its video.

## Goal

Explain CI and CD, build a GitHub Actions workflow with lint, test, validate and build checks, handle pipeline secrets, require checks before merging, and plan a rollback.

## Before you start

- **Builds on:** P2-V1 to P2-V4 (the scripts, repository and Dockerfile the pipeline checks).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `validate.yml`
- `nginx/default.conf`
- `lab-status.sh`
- `kev_report.py`
- `kev_sample.json`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Validate a configuration through GitHub Actions.**

Add the validate workflow to your repository, with an nginx configuration file and the sample data. Open a pull request with a deliberate mistake, such as the unquoted array or `lsten`. Watch the check fail and read the log. Fix it, push again, and watch it pass.

Then turn on branch protection so that the check is required. Record the failed run, the fix and the passing run.

## Lab walkthrough

The workflow file `validate.yml` is in the lesson folder and passes `actionlint` 1.7.12. The task also needs `nginx/default.conf`, a minimal server block such as `server { listen 80; root /usr/share/nginx/html; }`, plus `lab-status.sh`, `kev_report.py`, `kev_sample.json` and the Dockerfile from P2-V1, P2-V2 and P2-V4. The `ubuntu-24.04` runner image includes ShellCheck, Python 3 and Docker.

A failed step ends with GitHub's standard line, `Error: Process completed with exit code 1.`; the real error is a few lines above it.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
