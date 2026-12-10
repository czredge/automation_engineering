# P2-V11 · Writing Useful Prompts

Stage 2 · Automation and AI · lesson 23 of 88

*Vague question, vague answer. Turn a fuzzy troubleshooting prompt about a failing cron job into one that gets a precise, testable fix.*

**Book:** *Automation Engineering*, chapter P2-V11. The chapter explains the lesson and links to its video.

## Goal

Build a prompt from goal, context, constraints, examples and format, separate data from instructions, iterate with evidence, and save prompts that work as templates.

## Before you start

- **Builds on:** P2-V10 (context), P2-V2 (`kev_report.py`).
- **Time:** about 1.5 hours.
- **Needs:** includes `prompt-template.md`.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `kev_report.py`
- `prompt-template.md`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Improve a vague troubleshooting question.**

Pick a real problem from your lab, or reproduce this one: schedule `kev_report.py` in your crontab with a relative path, and read its log. Write the vague version first and save the answer.

Then rebuild it with the template: goal, context, constraints, an example and a format. Compare the two answers: which parts of the prompt made the biggest difference? Test the top hypothesis, and record the result.

## Lab walkthrough

The cron failure is real. Run from the home folder, as cron does, the script logs `ERROR could not load catalog from kev_sample.json: [Errno 2] No such file or directory: 'kev_sample.json'`; run from the project folder, it logs `INFO loaded 6 entries from kev_sample.json`. A schedule of `*/2 * * * *` runs every two minutes for quick testing; remove the line afterwards with `crontab -e`. `prompt-template.md` holds a blank template and the worked example.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
