# P2-V13 · AI for IT Work

Stage 2 · Automation and AI · lesson 25 of 88

*Never run an AI-written script on a server you care about until you've done this: review it, test it in a lab, fix it, keep the tests, then decide.*

**Book:** *Automation Engineering*, chapter P2-V13. The chapter explains the lesson and links to its video.

## Goal

Use AI for scripts, configuration review, documentation and troubleshooting, and review an AI-written script in five steps: read and lint, test, check details, fix, and keep the tests.

## Before you start

- **Builds on:** P2-V1 (Bash), P2-V12 (verification).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `cleanup_draft.sh`
- `cleanup_logs.sh`
- `test_cleanup.sh`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Review and test an AI-generated script in the lab.**

Ask an AI assistant for a small admin script, such as log cleanup, a disk space alert or a user report. Read it, run ShellCheck, and write down your questions. Build a throwaway fixture, and test normal use, missing arguments, odd file names and errors.

Fix what you find, add a dry run if it changes anything, and save your tests next to the script.

## Lab walkthrough

The lesson folder holds `cleanup_draft.sh` (the flawed draft, for practice; don't deploy it), `cleanup_logs.sh` (the reviewed version, dry run by default) and `test_cleanup.sh` (12 checks; pass it a script path to test another version). The terminal output in the video came from running them on Ubuntu 24.04 with Bash 5.2, GNU findutils 4.9.0 and ShellCheck 0.11. `test_cleanup.sh` works only inside a `mktemp -d` folder and deletes it on exit; still run AI-generated scripts only in the lab VM, from a snapshot.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
