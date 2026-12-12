"""A person clicking a link in the chat message: python click_chat.py <approval id> approve|reject <person>"""
import re, sys, requests
sid, d, by = sys.argv[1:4]
H = {"Authorization": "Bearer " + open("/srv/auto-lab/secrets/chat-bot-token").read().strip()}
text = next(m["text"] for m in reversed(requests.get("http://localhost:8300/api/channels/it-ops/messages", headers=H).json()) if m["text"].startswith(f"Approval {sid}"))
url = re.search(rf"{by}: .*?{d} (http\S+)", text).group(1) if d == "approve" else re.search(rf"{by}: .*?reject (http\S+)", text).group(1)
r = requests.get(url); print(r.status_code, r.text)
