# Lab: building your own API with FastAPI

A small API other automations call to find who has an asset (fictional asset register).

```bash
pip install fastapi uvicorn
python make_assets.py && python make_keys.py
npm pack swagger-ui-dist@5 && tar xzf swagger-ui-dist-*.tgz && mkdir -p static && cp package/swagger-ui-bundle.js package/swagger-ui.css static/
uvicorn assets_v1:app --port 8500        # the first try; stop it, then:
uvicorn assets_api:app --port 8500       # docs at http://localhost:8500/docs

K=$(cat helpdesk-bot.key)
curl -s localhost:8500/assets/LAP-0412 -H "X-API-Key: $K"
curl -s -G localhost:8500/assets --data-urlencode "owner=x' OR '1'='1" -H "X-API-Key: $K"
```

| File | What it is |
|---|---|
| `assets_v1.py` | the first try: SQL built with f-strings, `null` for unknown assets, no auth |
| `assets_api.py` | parameters in SQL, 404s, input patterns, response models, API keys, read vs write, docs served locally |
| `make_assets.py` | lab setup: 160 fictional assets in `assets.db` |
| `make_keys.py` | two API keys, one per caller |
| `WORKSHEET.md` | the task |

The docs page needs two files (Swagger UI). FastAPI loads them from a public CDN by default; this lab serves them from `static/` so the docs work without internet access. All data is fictional.
