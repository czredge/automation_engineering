"""Adoption: did the manager answer on each pre-start ticket, and how soon? python adoption.py"""
import datetime
from larkfield import HelpDesk
hd = HelpDesk("report-bot", "tickets:read"); rows, cursor = [], 0
while True:
    page = hd.request("GET", "/tickets", params={"limit": 100, "cursor": cursor})
    rows += [t for t in page["items"] if t["title"].startswith("Pre-start E-")]
    if not page.get("next_cursor"): break
    cursor = page["next_cursor"]
answered = 0
for t in rows:
    replies = [c for c in hd.request("GET", f"/tickets/{t['id']}/comments") if c["author"] == t["requester"]]
    if replies:
        answered += 1
        days = (datetime.datetime.fromisoformat(replies[0]["at"]) - datetime.datetime.fromisoformat(t["created"])).days
        when = "same day" if days == 0 else f"after {days} day(s)"
    else: when = "not answered"
    print(f"HD-{t['id']}  {t['requester']:<11} {t['title'].split(':')[1].split(',')[0].strip():<14} {when}")
print(f"managers answered {answered} of {len(rows)}")
