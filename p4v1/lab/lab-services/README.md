# Lab services: help desk and chat

Two small fictional services for the API and integration labs (FastAPI).

```bash
python3 -m venv venv && ./venv/bin/pip install fastapi uvicorn python-multipart
mkdir -p ~/.lab && chmod 700 ~/.lab
python3 - <<'PY'
import json, os, secrets
p = os.path.expanduser("~/.lab/ticketing-clients.json")
json.dump({"integration": {"secret": "lab-int-" + secrets.token_hex(12), "scopes": ["tickets:read", "tickets:write"]},
           "report-bot":  {"secret": "lab-rep-" + secrets.token_hex(12), "scopes": ["tickets:read"]}}, open(p, "w"), indent=1)
os.chmod(p, 0o600)
PY
TICKETING_CLIENTS="$(cat ~/.lab/ticketing-clients.json)" TICKETING_DB=./ticketing.db ./venv/bin/uvicorn ticketing:app --port 8200 &
CHAT_BOT_TOKEN=<make one> CHAT_DB=./chat.db ./venv/bin/uvicorn chat:app --port 8300 &
```

Docs: http://localhost:8200/docs and http://localhost:8300/docs. Both have `/_lab/faults` and `/_lab/reset` for practice.
