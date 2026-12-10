# D-V7 · Module Project: Source to Report

Module · Data Engineering Essentials · lesson 88 of 88

*Put the whole module together: land, check, transform and serve the shop's orders on a schedule, then prove it with a verify script. Its first run fails three checks, and the report's first draft shows a "drop" that isn't real.*

**Book:** *Automation Engineering*, chapter D-V7. The chapter explains the lesson and links to its video.

## Goal

Assemble a complete pipeline from application database to served report, use a verify script to find what's missing, label incomplete data honestly, backfill, and prove that reruns change nothing.

## Before you start

- **Builds on:** All of the module.
- **Time:** about 8–12 hours.
- **Needs:** includes the verify script.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your project

**Build the full pipeline from the application database to a served daily report, and prove it with the verify script.**

Run it on a schedule, with a run history and alerts. Pass every verify check, and prove that rerunning a day changes nothing. Then break one thing on purpose, and show where you found out. Hand in the flow drawing, the contract, the verify output, and one paragraph: what fails first at ten times the data?

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
