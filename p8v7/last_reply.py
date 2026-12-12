"""Show the latest PO request we sent (from the lab's Mailpit). python last_reply.py"""
import requests
m = requests.get("http://localhost:8025/api/v1/search", params={"query": 'subject:"PO number needed"', "limit": 1}, timeout=10).json()["messages"][0]
full = requests.get(f"http://localhost:8025/api/v1/message/{m['ID']}", timeout=10).json()
print(f"To: {full['To'][0]['Address']}\nSubject: {full['Subject']}\n\n{full['Text'].strip()}")
