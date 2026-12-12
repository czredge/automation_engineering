"""Stands in for the help desk portal: a manager answers on a ticket. python reply.py <ticket> <manager> "<answer>" """
import sys
from larkfield import HelpDesk
c = HelpDesk("helpdesk-staff", "tickets:update").request("POST", f"/tickets/{int(sys.argv[1])}/comments", json={"author": sys.argv[2], "text": sys.argv[3]})
print(f"HD-{c['ticket']}  {c['author']}: {c['text']}")
