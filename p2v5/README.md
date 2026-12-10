# P2-V5 · CI/CD

**Stage 2: Automation and AI** · Lesson 17 of 88

> Catch broken configurations before they reach a server. Set up a GitHub Actions pipeline that checks every change automatically and blocks the merge until it passes.

## Goal

Explain CI and CD, build a GitHub Actions workflow with lint, test, validate and build checks, handle pipeline secrets, require checks before merging, and plan a rollback.

## Before you start

- **Builds on:** P2-V1 to P2-V4 (the scripts, repository and Dockerfile the pipeline checks)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Validate a configuration through GitHub Actions.**

Add the validate workflow to your repository, with an nginx configuration file and the sample data. Open a pull request with a deliberate mistake, such as the unquoted array or `lsten`. Watch the check fail and read the log. Fix it, push again, and watch it pass.

Then turn on branch protection so that the check is required. Record the failed run, the fix and the passing run.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

The workflow file `validate.yml` is in the lesson folder and passes `actionlint` 1.7.12. The task also needs `nginx/default.conf`, a minimal server block such as `server { listen 80; root /usr/share/nginx/html; }`, plus `lab-status.sh`, `kev_report.py`, `kev_sample.json` and the Dockerfile from P2-V1, P2-V2 and P2-V4. The `ubuntu-24.04` runner image includes ShellCheck, Python 3 and Docker.

A failed step ends with GitHub's standard line, `Error: Process completed with exit code 1.`; the real error is a few lines above it.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V4](../p2v4/) · [All lessons](../README.md) · [P2-V6 →](../p2v6/)
