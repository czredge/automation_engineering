"""First try: an API other automations can call to find an asset's owner."""
import sqlite3
from fastapi import FastAPI
app = FastAPI(title="Asset owners")

def db():
    c = sqlite3.connect("assets.db"); c.row_factory = sqlite3.Row; return c

@app.get("/assets/{tag}")
def get_asset(tag: str):
    r = db().execute(f"SELECT * FROM assets WHERE tag = '{tag}'").fetchone()
    return dict(r) if r else None

@app.get("/assets")
def by_owner(owner: str):
    return [dict(r) for r in db().execute(f"SELECT * FROM assets WHERE owner = '{owner}'")]
