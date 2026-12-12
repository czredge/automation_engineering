# P2-V5 · CI/CD

Stage 2 · Automation and Ai · Lesson 17 of 88

*Catch broken configurations before they reach a server. Set up a GitHub Actions pipeline that checks every change automatically and blocks the merge until it passes.*

**Video:** this lesson's video is linked from chapter P2-V5 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Validate configuration changes automatically, and require the check before merging.

## Before you start

**Builds on:** P2-V1 to P2-V4 (the scripts, repository and Dockerfile the pipeline checks)

**Before you start:** Lab folder `p2v5`. Time: about 3 hours.

## Files

This folder holds:

- [`nginx/default.conf`](nginx/default.conf)
- [`validate.yml`](validate.yml)

## Steps

1. Copy the folder's `validate.yml` to `.github/workflows/validate.yml`, and its `nginx/default.conf` into your repository. Commit and push.
2. Open a pull request with a deliberate mistake, such as `lsten` in `nginx/default.conf`, or removing the quotes around an array in `lab-status.sh`.
3. In the pull request, open **Checks**, then the failed job's log. Find the cause:
 
```
nginx: [emerg] unknown directive "lsten" in <file>:<line>
Error: Process completed with exit code 1.
```
4. Fix the mistake, push again, and watch the check pass.
5. In **Settings → Branches**, add a rule for `main` that requires the `validate` check before merging.

## You're done when

- [ ] You have a failed run, the fix, and a passing run, all recorded.
- [ ] The `validate` check is required on `main`.

## If it doesn't work

- **The workflow doesn't start.** Check the path: `.github/workflows/validate.yml`, on the branch you pushed.
- **You can't require status checks.** On private repositories, this depends on your GitHub plan. Make the repository public with lab data only, or note the limit.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p2v4](../p2v4/) · [All lessons](../README.md) · [p2v6 →](../p2v6/)
