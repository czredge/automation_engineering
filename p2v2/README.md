# P2-V2 · Python Fundamentals

**Stage 2: Automation and AI** · Lesson 14 of 88

> Python is the most useful second skill in IT. Pull live data from a public API and turn it into a clean report, with logging and errors handled properly.

## Goal

Use Python's lists, dictionaries and counters, read and write files, JSON and CSV, call an API with a timeout, and handle failures with exceptions and logging.

## Before you start

- **Builds on:** P2-V1 (scripts and exit codes), P1-V9 (APIs and JSON)
- **Time:** about 3–4 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Retrieve API data and produce a report.**

Write `kev_report.py` in your lab VM. Test it first with a local sample file, then run it against the live feed. Report the total number of entries, how many were added in the last 30 days, and the top vendors.

Write the recent entries to a CSV file, and open it to check the result. Then break it on purpose: give it a missing file, and confirm that it logs an error and exits with code 1.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

The lesson folder has `kev_sample.json`, a small fictional sample that uses the real KEV field names (`cveID`, `vendorProject`, `product`, `dateAdded` and others under a top-level `vulnerabilities` list), so the same code works offline and against the live feed. The on-screen output came from running `kev_report.py` against that sample; against the live feed, the numbers are much larger (well over a thousand entries) and change over time.

For the error test, point the script at a file that doesn't exist and check `echo $?`: it should print 1, and the log line should say which file was missing.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V1](../p2v1/) · [All lessons](../README.md) · [P2-V3 →](../p2v3/)
