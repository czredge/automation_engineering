# P3-V3 · Python Automation Patterns

Stage 3 · Automation Foundations · lesson 34 of 88

*A nine-line script answers one question about one department. Turn it into a command-line tool with options, a settings file, logging and exit codes a scheduler can trust, and install it like any other command. On the way, it fails when run from another folder, with the wrong exit code.*

**Book:** *Automation Engineering*, chapter P3-V3. The chapter explains the lesson and links to its video.

## Goal

Turn a one-off script into a tool: command-line options with `argparse`, a settings file without secrets, logs kept apart from results, meaningful exit codes, settings found from any folder, and packaging with `pyproject.toml`.

## Before you start

- **Builds on:** P2-V2 (Python), P2-V11 (the cron working-folder problem), P3-V2 (the directory).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `config.toml`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Turn a one-off Python script into a configurable command-line tool with logging.**

Add options, a settings file and logging, with results and logs kept apart. Give it exit codes that mean something. Then package it, and run it from somewhere else, the way a scheduler will.

## Lab walkthrough

Before the lesson's runs, two group memberships were removed through the directory API, to create something to find; the full log is in `runs.log`. Test the three exit codes deliberately: a clean department (0), a department with a missing group (1), and a wrong directory address (2), checking `echo $?` after each. Then `cd /tmp` and run the tool again: it should find its settings and log to the same file as before.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
