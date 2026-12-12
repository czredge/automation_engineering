"""Stands in for suppliers: email five invoices to invoices@larkfield.example (the lab's Mailpit). python send_invoices.py"""
import smtplib
from email.message import EmailMessage
INVOICES = [("billing@nordicpallets.example", "Invoice INV-3101", "Please find our invoice for 40 pallets. Amount due: 1,840.00. Due in 30 days."),
            ("accounts@brightline-freight.example", "Invoice INV-3102 for PO-204417", "Freight Hamburg to Larkfield, 3 December. Amount due: 960.00."),
            ("ar@kellerpack.example", "Invoice INV-3103", "Stretch film, 12 rolls. Your order reference: PO-204502. Amount due: 312.50."),
            ("invoices@ridge-uniforms.example", "Invoice INV-3104", "Hi-vis jackets x 25. PO 204388. Amount due: 1,125.00."),
            ("billing@atlas-forklift.example", "Invoice INV-3105", "Quarterly forklift service, bay 2. Amount due: 2,400.00.")]
with smtplib.SMTP("localhost", 1025) as s:
    for frm, subject, body in INVOICES:
        m = EmailMessage(); m["From"], m["To"], m["Subject"] = frm, "invoices@larkfield.example", subject; m.set_content(body); s.send_message(m)
        print(f"sent  {subject:<32} from {frm}")
