# P5-V3 · Data Mapping and Transformation

**Stage 5: Workflow Automation Platforms** · Lesson 51 of 88

> Join an HR export and a badge list, map them into directory accounts, and check every record first. Validation catches an accented name, a missing department, a duplicate row and a missing badge. Then the rerun finds something no check could: a new starter with the same name as someone already here.

## Goal

Join data from two sources, map fields with expressions and lookup tables, parse dates with an explicit format, validate every record before writing, report problems by owner, and match people on a real identifier instead of a name.

## Before you start

- **Builds on:** P4-V3 (mapping and schemas), P5-V1 (n8n), P3-V2 (usernames)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Map fields between three fictional systems with different formats and validate the output.**

Write the mapping table first, with what happens to blank and odd values. Then build the join, the mapping and the checks. Report everything that needs a person, and whose data it is. Then rerun it, find the name clash, and propose the identifier that fixes it.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `badges-first.json`, `badges.json`, `build_starters.py`, `n8n_api.py`, `new-starters.csv`, `new-starters.json`, `README.md`, `report_starters.js`, `validate_starters.js`, `WORKSHEET.md`.

## Lab walkthrough

The workflow was created through n8n's API with `build_starters.py` and runs from a webhook, so each run can be repeated exactly. The first run's JSON output is shown compacted on screen, one record per line, with the content unchanged.

In your report, group the problems by whose data it is (HR, facilities, or the mapping itself). That turns a list of errors into three short messages to three teams, and makes your own bugs visible instead of hidden among theirs.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P5-V2](../p5v2/) · [All lessons](../README.md) · [P5-V4 →](../p5v4/)
