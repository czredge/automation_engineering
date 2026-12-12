# P3-V3 · Python Automation Patterns

Stage 3 · Automation Foundations · Lesson 34 of 88

*A nine-line script answers one question about one department. Turn it into a command-line tool with options, a settings file, logging and exit codes a scheduler can trust, and install it like any other command. On the way, it fails when run from another folder, with the wrong exit code.*

**Video:** this lesson's video is linked from chapter P3-V3 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Turn a one-off Python script into a configurable command-line tool with logging.

## Before you start

**Builds on:** P2-V2 (Python), P2-V11 (the cron working-folder problem), P3-V2 (the directory)

**Before you start:** Lab folder `p3v3`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`check_groups.py`](check_groups.py)
- [`config.example.toml`](config.example.toml)
- [`pyproject.toml`](pyproject.toml)
- [`src/groupcheck/__init__.py`](src/groupcheck/__init__.py)
- [`src/groupcheck/cli.py`](src/groupcheck/cli.py)

## Steps

1. Run the one-off, and note what it finds, what it misses, and its exit code. 
```
python3 check_groups.py; echo "exit=$?"
```
2. Install the tool, add its settings, and run it for every department, then for one: 
```
python3 -m venv .venv && .venv/bin/pip install -e .
mkdir -p ~/.config/groupcheck && cp config.example.toml ~/.config/groupcheck/config.toml   # then edit it
.venv/bin/groupcheck
.venv/bin/groupcheck --department sales --format csv
.venv/bin/groupcheck -v                   # debug logging
```
3. Test the three exit codes on purpose, with `echo $?` after each: a clean department (0), a department with a missing group (1), and a wrong directory address in the settings (2). Read what the log says for the wrong address.
4. Run it the way a scheduler will: `cd /tmp`, and run the tool again. It should find its settings, and log to the same file as before.
5. Add a `--fix` option that adds missing groups, but only when `--yes` is also given, and log every change it makes.

## You're done when

- [ ] The tool takes options, reads a settings file with no secrets in it, and keeps logs apart from results.
- [ ] You've seen exit codes 0, 1, and 2, each for the right reason.
- [ ] It works the same when run from `/tmp`.
- [ ] `--fix` changes nothing without `--yes`, and logs every change it makes.

## If it doesn't work

- **Run from another folder, it can't find `config.toml`, and exits 1.** It's looking in the current folder. Put the settings in `~/.config/groupcheck/`, and make "couldn't run" exit 2, not 1, which means "found problems".
- **The log ends up in the wrong folder.** `log_file` is a relative path. Make it absolute in the settings.
- **`import tomllib` fails.** `tomllib` is in the standard library from Python 3.11. Use 3.11 or later.

## About this kit

Turns a one-off script (`check_groups.py`) into a command-line tool (`groupcheck`) with options, a settings file, logging, exit codes and packaging.

```bash
python3 -m venv .venv && .venv/bin/pip install -e .
mkdir -p ~/.config/groupcheck && cp config.example.toml ~/.config/groupcheck/config.toml   # then edit it
.venv/bin/groupcheck                      # everyone, as text
.venv/bin/groupcheck --department sales --format csv
.venv/bin/groupcheck -v                   # debug logging
echo $?                                   # 0 all good, 1 something missing, 2 couldn't run
```

| File | What it is |
|---|---|
| `check_groups.py` | the one-off: one department, hard-coded groups, always exits 0 |
| `src/groupcheck/cli.py` | the tool: argparse, TOML settings, logging to the screen and a file, exit codes |
| `pyproject.toml` | packaging: `pip install` gives you a `groupcheck` command |
| `config.example.toml` | settings: directory URL, where the token file is, log file, groups per department |
| `WORKSHEET.md` | the task |

Needs Python 3.11 or later (for `tomllib`). These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p3v2](../p3v2/) · [All lessons](../README.md) · [p3v4 →](../p3v4/)
