"""What a help desk agent's tool does: log a ticket. python new_ticket.py <priority> <title> <requester>"""
import sys
from larkfield import HelpDesk
t = HelpDesk("helpdesk-staff", "tickets:create tickets:read").request("POST", "/tickets", json={"title": sys.argv[2], "requester": sys.argv[3], "priority": sys.argv[1], "description": "logged by phone"})
print(f"HD-{t['id']} {t['priority']}: {t['title']}")
