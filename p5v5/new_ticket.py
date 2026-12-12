import sys
from larkfield import HelpDesk
t = HelpDesk().request("POST", "/tickets", json={"title": sys.argv[1], "requester": "dana.kim", "priority": sys.argv[2] if len(sys.argv) > 2 else "normal"})
print(f"created HD-{t['id']}")
