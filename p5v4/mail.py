"""Read the lab mailbox (Mailpit): python mail.py [count]  - newest first, with each message's text."""
import sys, requests
H = "http://localhost:8025/api/v1"
for m in requests.get(f"{H}/messages", params={"limit": int(sys.argv[1]) if len(sys.argv) > 1 else 1}).json()["messages"]:
    body = requests.get(f"{H}/message/{m['ID']}").json()["Text"].strip()
    print(f"To: {m['To'][0]['Address']}\nSubject: {m['Subject']}\n{body}\n---")
