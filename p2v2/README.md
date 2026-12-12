# P2-V2 · Python Fundamentals

Stage 2 · Automation and Ai · Lesson 14 of 88

*Python is the most useful second skill in IT. Pull live data from a public API and turn it into a clean report, with logging and errors handled properly.*

**Video:** this lesson's video is linked from chapter P2-V2 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Retrieve data from an API and produce a report.

## Before you start

**Builds on:** P2-V1 (scripts and exit codes), P1-V9 (APIs and JSON)

**Before you start:** Lab folder `p2v2`. Time: about 3–4 hours.

## Files

This folder holds:

- [`kev_report.py`](kev_report.py)
- [`kev_sample.json`](kev_sample.json)

## Steps

1. Run the report against the offline sample first. It prints the total, the entries added in the last 30 days, and the top vendors, and writes the recent entries to a CSV file:
 
```
$ python3 kev_report.py kev_sample.json
INFO loaded 6 entries from kev_sample.json
```
2. Open the CSV it names, and check that the rows match the report.
3. Run it against CISA's live Known Exploited Vulnerabilities catalog. The numbers are much larger, and change over time:
 
```
python3 kev_report.py https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
```
4. Break it on purpose:
 
```
$ python3 kev_report.py missing.json; echo "exit=$?"
ERROR could not load catalog from missing.json: [Errno 2] No such file or directory: 'missing.json'
exit=1
```

## You're done when

- [ ] The report runs on the sample and on the live feed.
- [ ] The CSV matches the report.
- [ ] A missing file logs an error and exits 1.

## If it doesn't work

- **The live feed fails.** A proxy or firewall may block it. The script should log the error and exit 1, which is the behavior you're testing. Check the URL on cisa.gov; agency URLs sometimes move.
- **`ModuleNotFoundError: requests`.** Install it with `sudo apt install python3-requests`.

## About this kit

- `kev_sample.json` holds six fictional entries in the same format as CISA's feed. "Recent" means added in the 30 days before the catalog's `dateReleased`, so the sample gives the same answer whenever you run it: 3 recent entries.
- `missing.json` is deliberately not in this folder. Step 4 uses it to show what a failure looks like.
- The CSV is written to the folder you run the script from, as `kev_recent_<release date>.csv`.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p2v1](../p2v1/) · [All lessons](../README.md) · [p2v3 →](../p2v3/)
