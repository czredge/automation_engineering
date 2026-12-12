"""How many pre-start tickets exist per new starter (tickets after HD-<n>)? python count_prestart.py <n>"""
import collections, re, sys
from larkfield import HelpDesk
hd = HelpDesk("report-bot", "tickets:read"); after = int(sys.argv[1]); seen, cursor = collections.Counter(), 0
while True:
    page = hd.request("GET", "/tickets", params={"limit": 100, "cursor": cursor})
    for t in page["items"]:
        m = re.match(r"Pre-start:? (?:E-\d+ )?([^,]+),", t["title"])
        if m and t["id"] > after: seen[m.group(1)] += 1
    if not page.get("next_cursor"): break
    cursor = page["next_cursor"]
for name, n in seen.items(): print(f"{n} ticket(s)  {name}")
