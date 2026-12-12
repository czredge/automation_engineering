"""Show exactly what the model replied for one ticket. python show_reply.py M-02"""
import json, sys
from model import ask
PROMPT = "Classify this help desk ticket. Reply with JSON with the fields category, priority and summary."
t = next(json.loads(l) for l in open("incoming.jsonl") if json.loads(l)["id"] == sys.argv[1])
print(ask([{"role": "system", "content": PROMPT}, {"role": "user", "content": t["text"]}]).choices[0].message.content)
