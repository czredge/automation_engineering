# P4-V3 · Working with JSON and Schemas

Stage 4 · APIs and Integration · lesson 42 of 88

*Map a help desk ticket to a chat message. The first try crashes on the most important ticket and posts "Assigned to: None". Then JSON Schema checks both sides: it stops a 6,900-character message, catches a future version of the help desk, and quietly skips date checks until one package is installed.*

**Book:** *Automation Engineering*, chapter P4-V3. The chapter explains the lesson and links to its video.

## Goal

Map fields between two systems, including empty ones, write JSON Schemas for input and output, handle oversized values, reject unexpected input instead of crashing, and check that every validation rule actually runs.

## Before you start

- **Builds on:** P4-V1 (the help desk API), P2-V2 (JSON in Python).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `ticket-after-upgrade.json`
- `map_v1.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Map a ticket from the help desk format to the chat format, and validate both with JSON Schema.**

Write the mapping table, including what happens when a field is empty. Then write a schema for each side. Feed it a long ticket and a ticket from a future version. Make sure every check can fail, then post, post again, and get one message.

## Lab walkthrough

The full log is in `runs.log`. A mapping table is the design document here: one row per output field, with its source field, the rule, and what to do when the source is empty or unexpected. Write it before the code.

To test that every rule runs, make a small set of bad inputs, one per rule (a missing required field, an unknown priority, a wrong date format, a message that is too long), and check that each is rejected with the reason you expect. `ticket-after-upgrade.json` is made up to show what a future version might send; the lab's help desk doesn't send it.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
