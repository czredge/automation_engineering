"""Second try: never trust the reply. Parse it, check it against a schema, and count what fails and why."""
import json, collections
from jsonschema import Draft202012Validator
from model import ask
PROMPT = "Classify this help desk ticket. Reply with JSON with the fields category, priority and summary."
check = Draft202012Validator(json.load(open("schema.json")))
why = collections.Counter()
for line in open("incoming.jsonl"):
    t = json.loads(line)
    reply = ask([{"role": "system", "content": PROMPT}, {"role": "user", "content": t["text"]}]).choices[0].message.content
    try:
        c = json.loads(reply)
        errors = [e.message for e in check.iter_errors(c)]
    except json.JSONDecodeError:
        errors = ["not JSON: " + reply[:30].replace("\n", " ") + "..."]
    if errors: print(f"{t['id']}  INVALID  {errors[0][:90]}"); why[errors[0].split(":")[0][:40]] += 1
    else: why["valid"] += 1
print(dict(why))
