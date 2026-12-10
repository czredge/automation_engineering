# P3-V2 · PowerShell for Automation

Stage 3 · Automation Foundations · lesson 33 of 88

*Create accounts for six new hires from a CSV with PowerShell 7 on Linux, then report what happened. Along the way, names with accents break the usernames, a failed row loses its department, and a whole API response arrives as one object.*

**Book:** *Automation Engineering*, chapter P3-V2. The chapter explains the lesson and links to its video.

## Goal

Work with PowerShell objects, process a CSV row by row with per-row error handling, build safe usernames from real names, report results as objects, and avoid two classic pipeline traps.

## Before you start

- **Builds on:** P2-V1 (PowerShell basics), P1-V8 (accounts and groups), P3-V1 (new-hire setup).
- **Time:** about 2–3 hours.
- **Needs:** includes the new-hires CSV and the script.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Write a PowerShell script that creates fictional user accounts from a CSV and reports the result.**

Run the first try, find what fails, and fix the usernames and the report. Then check every new account's groups, using objects, not text. And run it twice. Write down what happened, because the next lessons fix it.

## Lab walkthrough

The full log, including two runs that printed nothing before the `Out-String -Width` fix, is in `runs.log`. Install PowerShell 7 in your lab VM following the lesson's README, then run the script with `pwsh`. The token for the lab directory comes from an environment variable for now; P3-V7 moves it to a proper store.

For the username function, a common approach normalizes the text to separate letters from their accents, removes the accent marks, lower-cases it and drops any remaining character outside the allowed set. Test it on the two failing names before running the whole CSV again.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
