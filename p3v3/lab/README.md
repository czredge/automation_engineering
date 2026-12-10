# Lab: Python automation patterns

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
