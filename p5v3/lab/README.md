# Lab: data mapping and transformation

Three fictional systems, three formats: an HR export (CSV: "Last, First", department codes, day/month/year dates), a facilities badge list (JSON, keyed by employee number), and the directory (usernames like first.last, department names). An n8n workflow joins and maps them, checks every record, creates the valid users, and reports the rest.

```bash
cd systems && python3 -m http.server 8600 &        # serves new-starters.csv and badges.json (start with badges-first.json as badges.json)
python build_starters.py                           # the first mapping
curl -s localhost:5678/webhook/new-starters | python -m json.tool
python build_starters.py fixed                     # strips accents from usernames
cp badges.json systems/badges.json                 # facilities adds Grace's badge
curl -s localhost:5678/webhook/new-starters | python -m json.tool
```

| File | What it is |
|---|---|
| `new-starters.csv`, `badges-first.json`, `badges.json` | the two source exports (fictional) |
| `build_starters.py`, `new-starters.json` | the workflow: get both exports, read the CSV, join on employee number, map, validate, create, report |
| `validate_starters.js` | the checks: username allowed, department known, date understood, badge present, no duplicate rows |
| `report_starters.js` | one summary: created, and what needs a person |
| `WORKSHEET.md` | the task |

n8n needs a header credential with the directory token. All people are fictional.
