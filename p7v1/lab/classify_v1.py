"""First try: ask for JSON, and trust it."""
import json
from model import ask
PROMPT = "Classify this help desk ticket. Reply with JSON with the fields category, priority and summary."
for line in list(open("incoming.jsonl"))[:12]:
    t = json.loads(line)
    reply = ask([{"role": "system", "content": PROMPT}, {"role": "user", "content": t["text"]}]).choices[0].message.content
    c = json.loads(reply)
    print(f"{t['id']}  {c['category']:<10} {c['priority']:<8} {c['summary'][:50]}")
