"""Lab setup: load 480 older tickets straight into the help desk's database (fictional), so there's something to page through."""
import sqlite3, random, datetime
random.seed(4)
TITLES = ["Password reset", "VPN not connecting", "Printer jams", "New starter account", "Shared mailbox access", "Software install request",
          "Laptop slow", "Monitor flickers", "Teams calls drop", "Badge reader fault", "Leaver account disable", "Outlook keeps asking for password"]
PEOPLE = ["luis.ortega", "dana.kim", "maria.chen", "sam.patel", "ana.ruiz", "jordan.lee", "priya.nair", "tom.becker"]
db = sqlite3.connect("/srv/auto-lab/data/ticketing.db")
start = datetime.datetime(2026, 9, 1, 8, tzinfo=datetime.timezone.utc)
for i in range(480):
    t = (start + datetime.timedelta(minutes=260 * i)).isoformat(timespec="seconds")
    db.execute("INSERT INTO tickets (title, description, requester, priority, status, created, updated) VALUES (?,?,?,?,?,?,?)",
               (random.choice(TITLES), "", random.choice(PEOPLE), random.choice(["low", "normal", "normal", "normal", "high"]),
                random.choice(["closed"] * 6 + ["resolved", "open"]), t, t))
db.commit()
print("tickets now:", db.execute("SELECT count(*), min(id), max(id) FROM tickets").fetchone())
