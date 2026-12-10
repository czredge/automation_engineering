"""Weekly help desk report: an Excel file from the ticket export, emailed to the leads.

  python weekly_report.py                    # last full week (Monday to Sunday)
  python weekly_report.py --week 2026-08-10  # the week starting that Monday
"""
import argparse, collections, csv, datetime, smtplib, os
from email.message import EmailMessage
from jinja2 import Template
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.chart import BarChart, Reference

p = argparse.ArgumentParser()
p.add_argument("--week", help="Monday of the week to report (default: last full week)")
p.add_argument("--tickets", default="tickets.csv")
p.add_argument("--to", default="helpdesk-leads@larkfield.example")
p.add_argument("--smtp", default=os.environ.get("SMTP_HOST", "localhost:1025"))
args = p.parse_args()

today = datetime.date.today()
start = datetime.date.fromisoformat(args.week) if args.week else today - datetime.timedelta(days=today.weekday() + 7)
end = start + datetime.timedelta(days=6)

rows = [r for r in csv.DictReader(open(args.tickets)) if start <= datetime.date.fromisoformat(r["opened"]) <= end]
if not rows:
    # an empty report looks like a quiet week; say so loudly instead of sending it
    raise SystemExit(f"no tickets between {start} and {end} in {args.tickets}: is the export up to date? Not sending.")
by = collections.defaultdict(list)
for r in rows:
    by[r["category"]].append(int(r["minutes"]))

# the spreadsheet
wb = Workbook(); ws = wb.active; ws.title = "By category"
ws.append(["Category", "Tickets", "Minutes", "Hours"])
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF"); cell.fill = PatternFill("solid", fgColor="1F3A5F")
for i, (cat, mins) in enumerate(sorted(by.items(), key=lambda kv: -len(kv[1])), start=2):
    ws.append([cat, len(mins), sum(mins), f"=C{i}/60"])
n = ws.max_row
ws.append(["Total", f"=SUM(B2:B{n})", f"=SUM(C2:C{n})", f"=SUM(D2:D{n})"])
ws[f"A{n+1}"].font = Font(bold=True)
for col, width in zip("ABCD", (28, 10, 10, 10)):
    ws.column_dimensions[col].width = width
for row in ws.iter_rows(min_row=2, min_col=4, max_col=4):
    row[0].number_format = "0.0"
chart = BarChart(); chart.title = "Tickets by category"; chart.legend = None
chart.add_data(Reference(ws, min_col=2, min_row=1, max_row=n), titles_from_data=True)
chart.set_categories(Reference(ws, min_col=1, min_row=2, max_row=n))
ws.add_chart(chart, "F2")
ws.page_setup.orientation = "landscape"            # prints on one page, chart included
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.page_setup.fitToWidth = 1
xlsx = f"helpdesk-week-{start}.xlsx"
wb.save(xlsx)

# the email
total = len(rows); hours = sum(sum(m) for m in by.values()) / 60
top_cat = max(by, key=lambda c: len(by[c])) if by else "none"
body = Template(open("email.txt.j2").read()).render(to_name="help desk leads", week_start=start, week_end=end, total=total, hours=hours,
                                                    top={"category": top_cat, "count": len(by.get(top_cat, []))})
msg = EmailMessage()
msg["Subject"] = f"Help desk report: week of {start}"
msg["From"] = "reports@larkfield.example"; msg["To"] = args.to
msg.set_content(body)
msg.add_attachment(open(xlsx, "rb").read(), maintype="application",
                   subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet", filename=xlsx)
host, port = args.smtp.split(":")
with smtplib.SMTP(host, int(port)) as s:
    s.send_message(msg)
print(f"{start}..{end}: {total} tickets, {hours:.1f} hours -> {xlsx}, emailed to {args.to}")
