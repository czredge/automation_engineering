# P2-V13 · AI for IT Work

**Stage 2: Automation and AI** · Lesson 25 of 88

> Never run an AI-written script on a server you care about until you've done this: review it, test it in a lab, fix it, keep the tests, then decide.

## Goal

Use AI for scripts, configuration review, documentation and troubleshooting, and review an AI-written script in five steps: read and lint, test, check details, fix, and keep the tests.

## Before you start

- **Builds on:** P2-V1 (Bash), P2-V12 (verification)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Review and test an AI-generated script in the lab.**

Ask an AI assistant for a small admin script, such as log cleanup, a disk space alert or a user report. Read it, run ShellCheck, and write down your questions. Build a throwaway fixture, and test normal use, missing arguments, odd file names and errors.

Fix what you find, add a dry run if it changes anything, and save your tests next to the script.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

The lesson folder holds `cleanup_draft.sh` (the flawed draft, for practice; don't deploy it), `cleanup_logs.sh` (the reviewed version, dry run by default) and `test_cleanup.sh` (12 checks; pass it a script path to test another version). The terminal output in the video came from running them on Ubuntu 24.04 with Bash 5.2, GNU findutils 4.9.0 and ShellCheck 0.11. `test_cleanup.sh` works only inside a `mktemp -d` folder and deletes it on exit; still run AI-generated scripts only in the lab VM, from a snapshot.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V12](../p2v12/) · [All lessons](../README.md) · [P2-V14 →](../p2v14/)
