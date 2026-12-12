"""Create two API keys: helpdesk-bot (read) and onboarding (read and change owners). Writes api-keys.json and one .key file per caller, mode 600."""
import json, os, secrets
keys = {secrets.token_urlsafe(24): {"name": "helpdesk-bot", "can_write": False},
        secrets.token_urlsafe(24): {"name": "onboarding", "can_write": True}}
json.dump(keys, open("api-keys.json", "w"), indent=1); os.chmod("api-keys.json", 0o600)
for k, v in keys.items():
    with open(f"{v['name']}.key", "w") as f: f.write(k)
    os.chmod(f"{v['name']}.key", 0o600)
print("keys for:", ", ".join(v["name"] for v in keys.values()))
