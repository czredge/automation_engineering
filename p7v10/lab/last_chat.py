"""Show the latest message in #it-ops (what the approvers see). python last_chat.py"""
import requests
H = {"Authorization": "Bearer " + open("/srv/auto-lab/secrets/chat-bot-token").read().strip()}
print(requests.get("http://localhost:8300/api/channels/it-ops/messages", headers=H, timeout=10).json()[-1]["text"])
