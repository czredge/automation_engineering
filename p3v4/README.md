# P3-V4 · Automating Files, Spreadsheets and Email

**Stage 3: Automation Foundations** · Lesson 35 of 88

> Turn a ticket export into a formatted Excel report with totals and a chart, and email it every week through a test mail server. Its first real run emailed an empty report that looked like a quiet week.

## Goal

Build an Excel workbook with formulas, formatting and a chart, render an email from a template, attach the file and send it through a test mail server, and refuse to send output that is empty or wrong.

## Before you start

- **Builds on:** P2-V2 (CSV and reports), P3-V3 (tools with settings and exit codes)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Generate a weekly report spreadsheet and email it through Mailpit.**

Build the workbook from the ticket export, with totals and a chart, and render the email from a template. Send it through Mailpit, and check both the message and the file. Then make sure it refuses to send a report that is empty, or wrong.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `email.txt.j2`, `README.md`, `tickets.csv`, `weekly_report.py`, `WORKSHEET.md`.

## Lab walkthrough

The screenshots in the video are real: the Mailpit web inbox and the workbook rendered by LibreOffice. Open the Mailpit web inbox from your lab VM's browser or with `curl` against its API, and check the attachment's name and type as well as the body.

`openpyxl` writes formulas without calculating them; a spreadsheet app calculates them when it opens the file. So if you read the file back with `openpyxl` to test it, you see the formulas, not the numbers. Test the totals in your own code, from the data, instead.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P3-V3](../p3v3/) · [All lessons](../README.md) · [P3-V5 →](../p3v5/)
