# P2-V11 · Writing Useful Prompts

**Stage 2: Automation and AI** · Lesson 23 of 88

> Vague question, vague answer. Turn a fuzzy troubleshooting prompt about a failing cron job into one that gets a precise, testable fix.

## Goal

Build a prompt from goal, context, constraints, examples and format, separate data from instructions, iterate with evidence, and save prompts that work as templates.

## Before you start

- **Builds on:** P2-V10 (context), P2-V2 (`kev_report.py`)
- **Time:** about 1.5 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Improve a vague troubleshooting question.**

Pick a real problem from your lab, or reproduce this one: schedule `kev_report.py` in your crontab with a relative path, and read its log. Write the vague version first and save the answer.

Then rebuild it with the template: goal, context, constraints, an example and a format. Compare the two answers: which parts of the prompt made the biggest difference? Test the top hypothesis, and record the result.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `prompt-template.md`, `README.md`.

## Lab walkthrough

The cron failure is real. Run from the home folder, as cron does, the script logs `ERROR could not load catalog from kev_sample.json: [Errno 2] No such file or directory: 'kev_sample.json'`; run from the project folder, it logs `INFO loaded 6 entries from kev_sample.json`. A schedule of `*/2 * * * *` runs every two minutes for quick testing; remove the line afterwards with `crontab -e`. `prompt-template.md` holds a blank template and the worked example.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V10](../p2v10/) · [All lessons](../README.md) · [P2-V12 →](../p2v12/)
