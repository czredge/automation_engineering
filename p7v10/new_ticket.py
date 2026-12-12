"""A requester raises a ticket (as the help desk web form would). python new_ticket.py <requester> "<title>" "<description>" """
import sys
from larkfield import HelpDesk
t = HelpDesk("helpdesk-staff", "tickets:create").request("POST", "/tickets", json={"requester": sys.argv[1], "title": sys.argv[2], "description": sys.argv[3]})
print(f"HD-{t['id']} created: \"{t['title']}\" from {t['requester']} ({t['priority']}, {t['status']})")
