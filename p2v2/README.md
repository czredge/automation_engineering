# P2-V2 · Python Fundamentals

Stage 2 · Automation and AI · lesson 14 of 88

*Python is the most useful second skill in IT. Pull live data from a public API and turn it into a clean report, with logging and errors handled properly.*

**Book:** *Automation Engineering*, chapter P2-V2. The chapter explains the lesson and links to its video.

## Goal

Use Python's lists, dictionaries and counters, read and write files, JSON and CSV, call an API with a timeout, and handle failures with exceptions and logging.

## Before you start

- **Builds on:** P2-V1 (scripts and exit codes), P1-V9 (APIs and JSON).
- **Time:** about 3–4 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `kev_report.py`
- `kev_sample.json`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Retrieve API data and produce a report.**

Write `kev_report.py` in your lab VM. Test it first with a local sample file, then run it against the live feed. Report the total number of entries, how many were added in the last 30 days, and the top vendors.

Write the recent entries to a CSV file, and open it to check the result. Then break it on purpose: give it a missing file, and confirm that it logs an error and exits with code 1.

## Lab walkthrough

The lesson folder has `kev_sample.json`, a small fictional sample that uses the real KEV field names (`cveID`, `vendorProject`, `product`, `dateAdded` and others under a top-level `vulnerabilities` list), so the same code works offline and against the live feed. The on-screen output came from running `kev_report.py` against that sample; against the live feed, the numbers are much larger (well over a thousand entries) and change over time.

For the error test, point the script at a file that doesn't exist and check `echo $?`: it should print 1, and the log line should say which file was missing.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
