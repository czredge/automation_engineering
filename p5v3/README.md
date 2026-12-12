# P5-V3 · Data Mapping and Transformation

Stage 5 · Workflow Automation Platforms · Lesson 51 of 88

*Join an HR export and a badge list, map them into directory accounts, and check every record first. Validation catches an accented name, a missing department, a duplicate row and a missing badge. Then the rerun finds something no check could: a new starter with the same name as someone already here.*

**Video:** this lesson's video is linked from chapter P5-V3 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Map fields between three fictional systems with different formats, and validate the output.

## Before you start

**Builds on:** P4-V3 (mapping and schemas), P5-V1 (n8n), P3-V2 (usernames)

**Before you start:** Lab folder `p5v3`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`badges-first.json`](badges-first.json)
- [`badges.json`](badges.json)
- [`build_starters.py`](build_starters.py)
- [`n8n_api.py`](n8n_api.py)
- [`new-starters.csv`](new-starters.csv)
- [`new-starters.json`](new-starters.json)
- [`report_starters.js`](report_starters.js)
- [`validate_starters.js`](validate_starters.js)

## Steps

1. Write the mapping table first: each directory field, which system it comes from, the expression, and what happens when the source is blank or odd.
2. Serve the two source exports, starting with the first badge list, and build the first mapping: 
```
mkdir -p systems && cp new-starters.csv systems/ && cp badges-first.json systems/badges.json
(cd systems && python3 -m http.server 8600 &)
python build_starters.py
curl -s localhost:5678/webhook/new-starters | python -m json.tool
```
3. Note which records were created and which need a person, and whose data each problem is: HR's, facilities', or the mapping's. Group your report that way.
4. Fix the accents in usernames, and run it again after facilities adds Grace's badge: 
```
python build_starters.py fixed
cp badges.json systems/badges.json
curl -s localhost:5678/webhook/new-starters | python -m json.tool
```
5. Every create now returns 409. Note which are fine, and which is a different person with the same name. Then propose the identifier the directory should store, and where the department code table should live so HR can change it.

## You're done when

- [ ] Your mapping table covers every field, including blank and odd values.
- [ ] Every invalid record is reported, grouped by whose data it is.
- [ ] You've found the name clash, and proposed an identifier that fixes it.

## If it doesn't work

- **The directory rejects a username such as José's.** The expression doesn't strip accents. Use `normalize('NFD')` and remove the accent marks first, as the fixed mapping does.
- **A 409 looks like the same person again.** Names aren't identifiers. Compare employee numbers before deciding it's a rerun.

## About this kit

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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p5v2](../p5v2/) · [All lessons](../README.md) · [p5v4 →](../p5v4/)
