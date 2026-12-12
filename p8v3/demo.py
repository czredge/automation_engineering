"""Proof of concept: for every signed contract in tonight's HR export, open a pre-start ticket and ask the manager
for equipment and access in chat. python demo.py hr_export.csv"""
import csv, sys
from larkfield import HelpDesk, Chat
hd, chat = HelpDesk("helpdesk-staff", "tickets:create"), Chat()
for r in csv.DictReader(open(sys.argv[1])):
    t = hd.request("POST", "/tickets", json={"requester": r["manager"], "priority": "normal",
        "title": f"Pre-start: {r['first_name']} {r['last_name']}, {r['role']}, starts {r['start_date']}",
        "description": f"Contract signed {r['contract_signed']}. Manager: {r['manager']}. Equipment and access: waiting for the manager."})
    chat.post("managers", {"author": "it-prestart", "text": f"@{r['manager']}: {r['first_name']} {r['last_name']} starts {r['start_date']} as {r['role']}. "
              f"What equipment and access do they need? Reply on HD-{t['id']}."})
    print(f"HD-{t['id']}  {r['first_name']} {r['last_name']}  starts {r['start_date']}")
