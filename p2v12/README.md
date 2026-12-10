# P2-V12 · Verifying AI Outputs

**Stage 2: Automation and AI** · Lesson 24 of 88

> AI answers sound right even when they're wrong. Catch an inaccurate explanation that nearly went into this course, and correct it with evidence.

## Goal

Recognize how AI explanations go wrong, split an answer into checkable claims, check them against primary sources and safe lab tests, write a corrected explanation, and treat AI-suggested commands and packages with care.

## Before you start

- **Builds on:** P2-V11 (the cron failure), P1-V11 (verify with evidence)
- **Time:** about 1.5 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Identify and correct an inaccurate explanation.**

Ask an AI assistant to explain something in your lab, such as why a command behaves differently under cron or `sudo`. Split the answer into checkable claims, and check each one against documentation or a safe test in your lab.

Mark each claim as confirmed, false or unverified, with the evidence. Then write the corrected explanation. If every claim checks out, try another question until you find one that doesn't.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `README.md`, `verification-checklist.md`.

## Lab walkthrough

Every terminal in the lesson is real output from Ubuntu 24.04 with cron `3.0pl1-184ubuntu2`. The commands: `strings /usr/sbin/cron | grep '^/usr/bin:'` (cron's built-in PATH; the crontab man page doesn't document this value, so the program itself is the primary source), `dpkg -S /bin/ip`, `ls -ld /bin`, and `env -i PATH=/usr/bin:/bin /bin/sh -c 'command -v ip; echo "exit=$?"'`. `verification-checklist.md` holds the claim log from the lesson, filled in, as a model for yours.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V11](../p2v11/) · [All lessons](../README.md) · [P2-V13 →](../p2v13/)
