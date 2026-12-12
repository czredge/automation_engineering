"""The latest message in a chat channel. python last_chat.py <channel>"""
import sys, requests
H = {"Authorization": "Bearer " + open("/srv/auto-lab/secrets/chat-bot-token").read().strip()}
print(requests.get(f"http://localhost:8300/api/channels/{sys.argv[1]}/messages", headers=H, timeout=10).json()[-1]["text"])
