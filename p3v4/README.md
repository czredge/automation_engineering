# P3-V4 · Automating Files, Spreadsheets and Email

Stage 3 · Automation Foundations · lesson 35 of 88

*Turn a ticket export into a formatted Excel report with totals and a chart, and email it every week through a test mail server. Its first real run emailed an empty report that looked like a quiet week.*

**Book:** *Automation Engineering*, chapter P3-V4. The chapter explains the lesson and links to its video.

## Goal

Build an Excel workbook with formulas, formatting and a chart, render an email from a template, attach the file and send it through a test mail server, and refuse to send output that is empty or wrong.

## Before you start

- **Builds on:** P2-V2 (CSV and reports), P3-V3 (tools with settings and exit codes).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Generate a weekly report spreadsheet and email it through Mailpit.**

Build the workbook from the ticket export, with totals and a chart, and render the email from a template. Send it through Mailpit, and check both the message and the file. Then make sure it refuses to send a report that is empty, or wrong.

## Lab walkthrough

The screenshots in the video are real: the Mailpit web inbox and the workbook rendered by LibreOffice. The full log is in `runs.log`. Open the Mailpit web inbox from your lab VM's browser or with `curl` against its API, and check the attachment's name and type as well as the body.

`openpyxl` writes formulas without calculating them; a spreadsheet app calculates them when it opens the file. So if you read the file back with `openpyxl` to test it, you see the formulas, not the numbers. Test the totals in your own code, from the data, instead.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
