"""Every 15 minutes: check new email in invoices@ for a PO number. No PO: ask the supplier the same day, tag it for AP,
and log it. Safe to run again. python po_check.py [--dry-run]"""
import datetime, json, os, re, smtplib, sqlite3, sys, requests
from email.message import EmailMessage
MAILPIT, MAILBOX = "http://localhost:8025/api/v1", "invoices@larkfield.example"
PO = re.compile(r"(?i)\bP\.?O\.?[-\s#:]*(\d{6})\b")      # PO-204417, PO 204388, PO#204388, P.O. 204611
dry = "--dry-run" in sys.argv
db = sqlite3.connect(os.environ.get("PO_CHECK_DB", "po_check.db"), isolation_level=None)
db.execute("CREATE TABLE IF NOT EXISTS seen (id TEXT PRIMARY KEY, outcome TEXT, at TEXT)")
REPLY = ("Hello,\n\nThank you for invoice {invoice}. We can't approve it without our purchase order (PO) number, which looks like PO-123456.\n"
         "Please reply to this email with the PO number. If you don't have one, ask the person who placed the order at Larkfield.\n\n"
         "Larkfield accounts payable (this message was sent automatically; replies go to a person)")
def log(**e):
    with open("po_check.log", "a") as f: f.write(json.dumps({"at": datetime.datetime.now().isoformat(timespec="seconds"), **e}) + "\n")
def main():
    msgs = requests.get(f"{MAILPIT}/search", params={"query": f"to:{MAILBOX}", "limit": 200}, timeout=10).json()["messages"]
    counts = {"PO found": 0, "PO requested": 0, "already checked": 0}
    for m in reversed(msgs):
        if db.execute("SELECT 1 FROM seen WHERE id=?", (m["ID"],)).fetchone(): counts["already checked"] += 1; continue
        full = requests.get(f"{MAILPIT}/message/{m['ID']}", timeout=10).json()
        text = full["Subject"] + "\n" + full.get("Text", ""); sender = full["From"]["Address"]
        invoice = (re.search(r"INV-\d+", text) or [full["Subject"]])[0]
        found = PO.search(text)
        if found: outcome = "PO found"; detail = "PO-" + found.group(1)
        else:
            outcome = "PO requested"; detail = sender
            if not dry:
                r = EmailMessage(); r["From"], r["To"], r["Reply-To"] = "ap@larkfield.example", sender, "ap@larkfield.example"
                r["Subject"] = f"Re: {full['Subject']}: PO number needed"; r.set_content(REPLY.format(invoice=invoice))
                with smtplib.SMTP("localhost", 1025) as s: s.send_message(r)
        if not dry:
            requests.put(f"{MAILPIT}/tags", json={"IDs": [m["ID"]], "Tags": [outcome.replace(" ", "-").lower()]}, timeout=10)
            db.execute("INSERT INTO seen VALUES (?,?,?)", (m["ID"], outcome, datetime.datetime.now().isoformat(timespec="seconds")))
            log(invoice=invoice, sender=sender, outcome=outcome, detail=detail)
        counts[outcome] += 1; print(f"{outcome:<13} {invoice:<9} {detail}")
    print(", ".join(f"{v} {k}" for k, v in counts.items()))
if __name__ == "__main__": main()
