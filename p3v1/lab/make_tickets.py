"""Make a fictional help desk export: three months of tickets for Larkfield Supply (fictional).

Seeded, so everyone gets the same file.
"""
import csv, random, datetime
random.seed(7)
# category: (tickets per month, typical minutes, spread, resolution paths)
TASKS = {
    "Password reset":            (410, 6,  1.5, ["verify identity, reset, confirm"]),
    "New-hire account setup":    (24,  70, 12,  ["create account, add groups, mailbox, licenses, welcome email"]),
    "VPN not connecting":        (118, 26, 22,  ["reinstall client", "expired certificate", "home router", "ISP outage", "MFA app", "escalate to network"]),
    "Shared mailbox access":     (86,  11, 3,   ["check approval, add permission, confirm"]),
    "Leaver account disable":    (19,  38, 8,   ["disable account, remove groups, forward mail, revoke tokens, note in HR system"]),
    "Printer problem":           (64,  18, 14,  ["paper jam", "driver", "queue stuck", "replace toner", "network"]),
    "Software install request":  (52,  21, 9,   ["approved package", "needs license", "not allowed"]),
}
start = datetime.date(2026, 6, 1)
rows, n = [], 1
for month in range(3):
    for cat, (per_month, typical, spread, paths) in TASKS.items():
        for _ in range(int(random.gauss(per_month, per_month * 0.08))):
            day = start + datetime.timedelta(days=month * 30 + random.randrange(30))
            minutes = max(2, round(random.gauss(typical, spread)))
            rows.append([f"HD-{n:05d}", day.isoformat(), cat, minutes, random.choice(paths)]); n += 1
rows.sort(key=lambda r: r[1])
with open("tickets.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "opened", "category", "minutes", "resolution"]); w.writerows(rows)
print(f"wrote tickets.csv: {len(rows)} tickets")
