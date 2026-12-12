"""Stands in for one supplier: email one invoice to invoices@. python send_one.py <from> "<subject>" "<body>" """
import smtplib, sys
from email.message import EmailMessage
m = EmailMessage(); m["From"], m["To"], m["Subject"] = sys.argv[1], "invoices@larkfield.example", sys.argv[2]; m.set_content(sys.argv[3])
with smtplib.SMTP("localhost", 1025) as s: s.send_message(m)
print(f"sent  {sys.argv[2]}  from {sys.argv[1]}")
