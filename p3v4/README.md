# P3-V4 · Automating Files, Spreadsheets and Email

Stage 3 · Automation Foundations · Lesson 35 of 88

*Turn a ticket export into a formatted Excel report with totals and a chart, and email it every week through a test mail server. Its first real run emailed an empty report that looked like a quiet week.*

**Video:** this lesson's video is linked from chapter P3-V4 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Generate a weekly report spreadsheet and email it through Mailpit.

## Before you start

**Builds on:** P2-V2 (CSV and reports), P3-V3 (tools with settings and exit codes)

**Before you start:** Lab folder `p3v4`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`email.txt.j2`](email.txt.j2)
- [`tickets.csv`](tickets.csv)
- [`weekly_report.py`](weekly_report.py)

## Steps

1. Set up, and start Mailpit: SMTP on port 1025, a web inbox on port 8025. Install it from its website, or run it in Docker instead of `mailpit &`: `docker run -d --name mailpit --restart unless-stopped -p 127.0.0.1:1025:1025 -p 127.0.0.1:8025:8025 axllent/mailpit`. Later lessons use the same Mailpit. 
```
python3 -m venv venv && ./venv/bin/pip install openpyxl jinja2
mailpit &
```
2. Run the report with no options. It looks for the last full week, finds no tickets, and refuses to send. Note the exit code, and why refusing is better than sending. 
```
./venv/bin/python weekly_report.py; echo "exit=$?"
```
3. Run it for a week with data: 
```
./venv/bin/python weekly_report.py --week 2026-08-17
```
4. Open the email in Mailpit, from the VM's browser or with `curl` against its API. Check the body, and the attachment's name and type. Open the workbook in a spreadsheet app, and check that the totals in the email match the sheet.
5. Open the file with `openpyxl` and print the Total row: you'll see formulas, not numbers, because `openpyxl` doesn't calculate them. Test totals in your own code, from the data.
6. Change the template so the email also lists the top three categories. Then add a `--dry-run` option that writes the file but prints the email instead of sending it.

## You're done when

- [ ] The script refuses to send an empty report, with a non-zero exit code.
- [ ] The report for 2026-08-17 is in Mailpit, with the workbook attached, and its totals match the sheet.
- [ ] The email lists the top three categories, and `--dry-run` sends nothing.

## If it doesn't work

- **The email arrives with an empty report, and exit code 0.** That's the mistake in the lesson's first run: the fictional export ends in August. Keep the guard that refuses to send when there are no rows.
- **The chart is cut off when printed.** Set the page to landscape and fit to one page, as the fixed script does.
- **Nothing arrives in Mailpit.** Mailpit isn't running, or the script isn't sending to `localhost:1025`. Start it, and check its web inbox on port 8025.

## About this kit

Builds a weekly help desk report as an Excel file (with totals and a chart) from the ticket export, and emails it through Mailpit, a test mail server that catches everything.

```bash
python3 -m venv venv && ./venv/bin/pip install openpyxl jinja2
mailpit &                                   # SMTP on 1025, web inbox on http://localhost:8025
./venv/bin/python weekly_report.py --week 2026-08-17
./venv/bin/python weekly_report.py          # last full week: refuses to send if there are no tickets
```

| File | What it is |
|---|---|
| `weekly_report.py` | reads `tickets.csv`, writes `helpdesk-week-<date>.xlsx` (header style, formulas, chart, fits one page), emails it with the file attached |
| `email.txt.j2` | the email body template (Jinja2) |
| `tickets.csv` | the fictional ticket export from the first lesson of this stage |
| `WORKSHEET.md` | the task |

Mailpit: https://mailpit.axllent.org. Never point a lab script at a real mail server. All data and addresses are fictional.

These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p3v3](../p3v3/) · [All lessons](../README.md) · [p3v5 →](../p3v5/)
