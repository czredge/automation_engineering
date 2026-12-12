"""A tiny durable queue in SQLite: enough to show the pattern (later lessons use a real message broker)."""
import sqlite3, time
def q():
    c = sqlite3.connect("queue.db", isolation_level=None)
    c.execute("""CREATE TABLE IF NOT EXISTS messages (id TEXT PRIMARY KEY, body TEXT, state TEXT DEFAULT 'ready',
                 tries INT DEFAULT 0, next_try REAL DEFAULT 0, last_error TEXT)""")
    return c
def put(c, mid, body):
    c.execute("INSERT OR IGNORE INTO messages (id, body) VALUES (?, ?)", (mid, body))     # the same event twice is stored once
