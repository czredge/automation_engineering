# P5-V3 · Data Mapping and Transformation

Stage 5 · Workflow Automation Platforms · lesson 51 of 88

*Join an HR export and a badge list, map them into directory accounts, and check every record first. Validation catches an accented name, a missing department, a duplicate row and a missing badge. Then the rerun finds something no check could: a new starter with the same name as someone already here.*

**Book:** *Automation Engineering*, chapter P5-V3. The chapter explains the lesson and links to its video.

## Goal

Join data from two sources, map fields with expressions and lookup tables, parse dates with an explicit format, validate every record before writing, report problems by owner, and match people on a real identifier instead of a name.

## Before you start

- **Builds on:** P4-V3 (mapping and schemas), P5-V1 (n8n), P3-V2 (usernames).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `build_starters.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Map fields between three fictional systems with different formats and validate the output.**

Write the mapping table first, with what happens to blank and odd values. Then build the join, the mapping and the checks. Report everything that needs a person, and whose data it is. Then rerun it, find the name clash, and propose the identifier that fixes it.

## Lab walkthrough

The workflow was created through n8n's API with `build_starters.py` and runs from a webhook, so each run can be repeated exactly; the full log is in `runs.log`. The first run's JSON output is shown compacted on screen, one record per line, with the content unchanged.

In your report, group the problems by whose data it is (HR, facilities, or the mapping itself). That turns a list of errors into three short messages to three teams, and makes your own bugs visible instead of hidden among theirs.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
