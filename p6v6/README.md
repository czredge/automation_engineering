# P6-V6 · Change Management and Rollback

Stage 6 · Operating Automation Safely · lesson 62 of 88

*Ship a real change to an approval workflow the careful way: Git, a reviewed diff, tests against a staging copy, a change record and a traceable deploy. Then a timed rollback drill finds what a drill should: the wrong command, tests that vanished with the revert, a leftover fault, and requests in flight that ignore the rollback.*

**Book:** *Automation Engineering*, chapter P6-V6. The chapter explains the lesson and links to its video.

## Goal

Put what's running into Git and check for drift, review a workflow change through its source, test on a staging copy that touches nothing, write a change record with the rollback first, deploy traceably, update every check that knows the process, and run a timed rollback drill.

## Before you start

- **Builds on:** P2-V3 (Git), P2-V8 (change records), P5-V7 (reviewing workflows), P5-V8 (the access workflow).
- **Time:** about 3 hours.
- **Needs:** includes the Git history as a bundle.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Ship a workflow change through review and testing, then roll it back cleanly.**

Get what's running into Git, and check that it matches. Make the change on a branch, review the source, and test it on a copy that touches nothing. Write the change record, deploy, and run every check you have, including the end-to-end one. Then roll it back, time it, and write down what the drill found. It will find something.

## Lab walkthrough

The full log is in `runs.log`, and the whole Git history is in the lab kit as a bundle you can clone. Reverting a merge needs `git revert -m 1 <merge>`, which says which parent to keep; practice it before you need it. The test requests left waiting for approval were rejected afterwards, so none of them granted access.

n8n's paid editions have their own environments and version history; the lesson uses Git and the public API so that it works anywhere.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
