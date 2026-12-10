# P3-V3 · Python Automation Patterns

**Stage 3: Automation Foundations** · Lesson 34 of 88

> A nine-line script answers one question about one department. Turn it into a command-line tool with options, a settings file, logging and exit codes a scheduler can trust, and install it like any other command. On the way, it fails when run from another folder, with the wrong exit code.

## Goal

Turn a one-off script into a tool: command-line options with `argparse`, a settings file without secrets, logs kept apart from results, meaningful exit codes, settings found from any folder, and packaging with `pyproject.toml`.

## Before you start

- **Builds on:** P2-V2 (Python), P2-V11 (the cron working-folder problem), P3-V2 (the directory)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Turn a one-off Python script into a configurable command-line tool with logging.**

Add options, a settings file and logging, with results and logs kept apart. Give it exit codes that mean something. Then package it, and run it from somewhere else, the way a scheduler will.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `check_groups.py`, `config.example.toml`, `pyproject.toml`, `README.md`, `src/`, `WORKSHEET.md`.

## Lab walkthrough

Before the lesson's runs, two group memberships were removed through the directory API, to create something to find. Test the three exit codes deliberately: a clean department (0), a department with a missing group (1), and a wrong directory address (2), checking `echo $?` after each. Then `cd /tmp` and run the tool again: it should find its settings and log to the same file as before.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P3-V2](../p3v2/) · [All lessons](../README.md) · [P3-V4 →](../p3v4/)
