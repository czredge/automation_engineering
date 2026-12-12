"""Create the tickets this lesson maps (fictional)."""
from larkfield import HelpDesk
hd = HelpDesk()
log = "\n".join(f"2026-11-28 07:{i % 60:02d}:{i % 60:02d} WARN sync: mailbox move retry {i} for user group FIN-AP" for i in range(90))
for t in [dict(title="Warehouse scanners can't reach inventory app", requester="dana.kim", priority="urgent",
               description="All handheld scanners in building B show 'server unavailable' since 07:40."),
          dict(title="Payroll export missing two employees", requester="maria.chen", priority="high",
               description="The weekly payroll file has 312 rows; HR expects 314."),
          dict(title="Mailbox migration errors for finance", requester="sam.patel", priority="high",
               description="Pasting the sync log:\n" + log)]:
    r = hd.request("POST", "/tickets", json=t)
    print(r["id"], r["priority"], r["title"], f"({len(r['description'])} chars)")
hd.request("PATCH", "/tickets/10", json={"assignee": "ana.ruiz", "status": "in_progress"})
