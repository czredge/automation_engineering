"""Look for our secrets where they shouldn't be: chat channels and log files.
Matches known secret values exactly, and anything that looks like a bearer token or client_secret."""
import glob, json, re, requests
H = {"Authorization": "Bearer " + open("/srv/auto-lab/secrets/chat-bot-token").read().strip()}
known = {f"help desk client {k}": v["secret"] for k, v in json.load(open("/srv/auto-lab/secrets/ticketing-clients.json")).items()}
for f in glob.glob("/srv/auto-lab/secrets/dir-*") + ["/srv/auto-lab/secrets/chat-bot-token"]: known[f"token file {f.rsplit('/', 1)[1]}"] = open(f).read().strip()
PATTERNS = [re.compile(r"Bearer\s+([A-Za-z0-9_\-]{20,})"), re.compile(r"client_secret=([A-Za-z0-9_\-]{20,})")]
def check(where, text):
    for name, value in known.items():
        if value and value in text: print(f"{where}: contains the current secret of {name}")
    for p in PATTERNS:
        for m in p.finditer(text):
            if m.group(1) not in known.values(): print(f"{where}: looks like a credential: {m.group(0)[:22]}...")
for ch in ("it-ops", "general", "helpdesk-urgent"):
    for m in requests.get(f"http://localhost:8300/api/channels/{ch}/messages", headers=H).json():
        check(f"chat #{ch} message {m['id']} by {m['author']}", m["text"])
for f in glob.glob("/srv/auto-lab/work/*/*.log"): check(f"log {f.split('/work/')[1]}", open(f, errors="ignore").read())
