"""Asset owners API: look up who has an asset, and what a person has. For other automations to call.

  uvicorn assets_api:app --port 8500        docs at http://localhost:8500/docs
Auth: X-API-Key header. Keys in api-keys.json: {"<key>": {"name": "...", "can_write": false}}
"""
import json, sqlite3
from typing import Annotated
from fastapi import FastAPI, HTTPException, Depends, Header, Path, Query
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI(title="Asset owners (fictional)", version="1.0", docs_url=None,
              description="Who has which asset. Used by the help desk and onboarding automations.")
app.mount("/static", StaticFiles(directory="static"), name="static")   # docs files served locally: no CDN needed

@app.get("/docs", include_in_schema=False)
def docs():
    return get_swagger_ui_html(openapi_url="/openapi.json", title="Asset owners: docs",
                               swagger_js_url="/static/swagger-ui-bundle.js", swagger_css_url="/static/swagger-ui.css")
KEYS = json.load(open("api-keys.json"))
TAG = r"^[A-Z]{3}-[0-9]{4}$"
USER = r"^[a-z]+\.[a-z]+$"

class Asset(BaseModel):
    tag: str = Field(examples=["LAP-0412"])
    model: str
    owner: str | None = Field(description="username, or null when the asset is in stock")
    location: str

class OwnerChange(BaseModel):
    owner: str | None = Field(pattern=USER, description="new owner's username, or null to return it to stock")

def db():
    c = sqlite3.connect("assets.db"); c.row_factory = sqlite3.Row; return c

def caller(x_api_key: Annotated[str, Header()] = ""):
    if x_api_key not in KEYS: raise HTTPException(401, "missing or unknown X-API-Key")
    return KEYS[x_api_key]

@app.get("/assets/{tag}", response_model=Asset)
def get_asset(tag: Annotated[str, Path(pattern=TAG)], who=Depends(caller)):
    r = db().execute("SELECT * FROM assets WHERE tag = ?", (tag,)).fetchone()     # ? = a parameter, never pasted into the SQL
    if not r: raise HTTPException(404, f"no asset {tag}")
    return dict(r)

@app.get("/assets", response_model=list[Asset])
def by_owner(owner: Annotated[str, Query(pattern=USER)], who=Depends(caller)):
    return [dict(r) for r in db().execute("SELECT * FROM assets WHERE owner = ? ORDER BY tag", (owner,))]

@app.put("/assets/{tag}/owner", response_model=Asset)
def set_owner(tag: Annotated[str, Path(pattern=TAG)], change: OwnerChange, who=Depends(caller)):
    if not who["can_write"]: raise HTTPException(403, f"{who['name']} can read, not change owners")
    with db() as c:
        if c.execute("UPDATE assets SET owner = ? WHERE tag = ?", (change.owner, tag)).rowcount == 0:
            raise HTTPException(404, f"no asset {tag}")
        return dict(c.execute("SELECT * FROM assets WHERE tag = ?", (tag,)).fetchone())
