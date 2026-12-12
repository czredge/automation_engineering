# P4-V6 · Building Your Own API with FastAPI

Stage 4 · Apis and Integration · Lesson 45 of 88

*Build a small API that tells other automations who has an asset. The first version answers "null" with a 200 for assets that don't exist, and hands over the whole register to one crafted query. The second validates input, returns honest errors, uses SQL parameters, checks API keys and documents itself.*

**Video:** this lesson's video is linked from chapter P4-V6 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Build a small API that other automations can call to look up fictional asset owners.

## Before you start

**Builds on:** P1-V9 (APIs and SQL), P4-V1 (status codes)

**Before you start:** Lab folder `p4v6`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`assets_api.py`](assets_api.py)
- [`assets_v1.py`](assets_v1.py)
- [`make_assets.py`](make_assets.py)
- [`make_keys.py`](make_keys.py)

## Steps

1. Set up the data, the keys, and the two files the docs page needs, served locally: 
```
pip install fastapi uvicorn
python make_assets.py && python make_keys.py
npm pack swagger-ui-dist@5 && tar xzf swagger-ui-dist-*.tgz && mkdir -p static \
  && cp package/swagger-ui-bundle.js package/swagger-ui.css static/
```
2. Run the first try, and break it: ask for an asset that doesn't exist, then send the injection. Use `curl -i`, so you see status codes as well as bodies. 
```
uvicorn assets_v1:app --port 8500
K=$(cat helpdesk-bot.key)
curl -i localhost:8500/assets/LAP-0412 -H "X-API-Key: $K"
curl -i -G localhost:8500/assets --data-urlencode "owner=x' OR '1'='1" -H "X-API-Key: $K"
```
3. Stop it, run `assets_api.py` on the same port, and repeat both requests. Add one with no key, and one with a lowercase tag, and note each status code.
4. Test the matrix of callers and actions: no key, the help desk bot reading, the bot writing, and onboarding writing.
5. Remove the `pattern` from the `owner` parameter, send the injection again, and note what protects you now.
6. Ask someone who hasn't seen the code to make one successful call using only `/docs`. Every question they ask is a missing description.

## You're done when

- [ ] Unknown assets return 404, and the injection returns no assets.
- [ ] Each caller gets the status code the lesson shows: reading and writing are separate.
- [ ] Someone else made a successful call from `/docs` alone.

## If it doesn't work

- **The `/docs` page is blank.** FastAPI loads Swagger UI from a public CDN by default. Serve the two files from `static/`, as in step 1.
- **The injection returns all 160 assets.** The SQL is built with f-strings, as in `assets_v1.py`. Pass values as parameters.

## About this kit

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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p4v5](../p4v5/) · [All lessons](../README.md) · [p4v7 →](../p4v7/)
