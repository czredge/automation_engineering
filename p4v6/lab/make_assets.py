"""Lab setup: a fictional asset register in SQLite (assets.db)."""
import sqlite3, random
random.seed(11)
PEOPLE = ["luis.ortega", "dana.kim", "maria.chen", "sam.patel", "ana.ruiz", "jordan.lee", "priya.nair", "tom.becker"]
KINDS = [("LAP", "Laptop 14in"), ("MON", "Monitor 27in"), ("SCN", "Handheld scanner"), ("PHN", "Desk phone")]
db = sqlite3.connect("assets.db")
db.execute("DROP TABLE IF EXISTS assets")
db.execute("CREATE TABLE assets (tag TEXT PRIMARY KEY, model TEXT, owner TEXT, location TEXT)")
n = 0
for prefix, model in KINDS:
    for i in range(1, 41):
        owner = random.choice(PEOPLE + [None])        # some assets are in stock, with no owner
        db.execute("INSERT INTO assets VALUES (?,?,?,?)", (f"{prefix}-{400 + i:04d}", model, owner, random.choice(["Building A", "Building B", "Warehouse"]))); n += 1
db.commit(); print(f"assets.db: {n} assets")
