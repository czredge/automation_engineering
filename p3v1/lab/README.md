# Lab: what to automate, and what not to

A fictional help desk (Larkfield Supply) exported three months of tickets. Find where the time goes, then decide what's worth automating.

```bash
python3 -m venv venv && ./venv/bin/pip install pyyaml
./venv/bin/python make_tickets.py   # recreates tickets.csv (seeded: same data every time)
./venv/bin/python hours.py           # tickets, minutes, hours and resolution paths per category
./venv/bin/python score.py           # hours saved, payback and a decision per task, from tasks.yaml
```

| File | What it is |
|---|---|
| `tickets.csv` | the fictional ticket export: id, opened, category, minutes, resolution |
| `hours.py` | where the time goes |
| `tasks.yaml` | the help desk lead's judgments: share of time saved, build and upkeep hours, risk |
| `score.py` | turns hours and judgments into payback and a decision |
| `process-map-template.md` | map one task step by step before you automate it |
| `WORKSHEET.md` | the task |

All names and data are fictional.
