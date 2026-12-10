# P3-V2 · PowerShell for Automation

**Stage 3: Automation Foundations** · Lesson 33 of 88

> Create accounts for six new hires from a CSV with PowerShell 7 on Linux, then report what happened. Along the way, names with accents break the usernames, a failed row loses its department, and a whole API response arrives as one object.

## Goal

Work with PowerShell objects, process a CSV row by row with per-row error handling, build safe usernames from real names, report results as objects, and avoid two classic pipeline traps.

## Before you start

- **Builds on:** P2-V1 (PowerShell basics), P1-V8 (accounts and groups), P3-V1 (new-hire setup)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Write a PowerShell script that creates fictional user accounts from a CSV and reports the result.**

Run the first try, find what fails, and fix the usernames and the report. Then check every new account's groups, using objects, not text. And run it twice. Write down what happened, because the next lessons fix it.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `new-hires.csv`, `New-LabUsers.first-try.ps1`, `New-LabUsers.ps1`, `README.md`, `roles.psd1`, `WORKSHEET.md`.

## Lab walkthrough

Install PowerShell 7 in your lab VM following the lesson's README, then run the script with `pwsh`. The token for the lab directory comes from an environment variable for now; P3-V7 moves it to a proper store.

For the username function, a common approach normalizes the text to separate letters from their accents, removes the accent marks, lower-cases it and drops any remaining character outside the allowed set. Test it on the two failing names before running the whole CSV again.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P3-V1](../p3v1/) · [All lessons](../README.md) · [P3-V3 →](../p3v3/)
