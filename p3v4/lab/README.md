# Lab: files, spreadsheets and email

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
