# P3-V6 · Errors, Retries and Idempotency

Stage 3 · Automation Foundations · lesson 37 of 88

*An outage halfway through leaves a new hire with an account but no groups, and rerunning the script can't fix it. Rewrite it to look before it acts, add only what's missing, and retry only the errors that can go away on their own.*

**Book:** *Automation Engineering*, chapter P3-V6. The chapter explains the lesson and links to its video.

## Goal

Tell bad input, permanent errors, temporary errors and partial failures apart, make a script idempotent by comparing desired and actual state, retry temporary errors with backoff and jitter, and recover from an outage by simply running again.

## Before you start

- **Builds on:** P3-V2 (the account script), P2-V6 (idempotency).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Make the account script safe to run twice, and recover cleanly from a failure halfway through.**

Break the old script halfway with the fault switch, and see what is left behind. Then rewrite it to look first and add only what's missing. Retry only the errors that can go away, with backoff. Then prove it: fail it halfway, rerun to finish, and rerun once more to see nothing change.

## Lab walkthrough

The full log is in `runs.log`, with the terminal's color codes in the warnings removed on screen. The fault switch's README says how to set "allow N writes, then fail M". Placing the fault after the fifth write is what leaves Tom half-finished; the lesson's first attempt placed it after the seventh write, which failed whole users instead, and is also in the log.

Good evidence is three runs side by side: the failed run with its exit code 1, the recovery run listing Tom as "fixed", and the final run with every hire "unchanged" and exit code 0.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
