"""Valid isn't right: compare the structured-output answers with what a person said each ticket is."""
import json
from model import ask
from classify import PROMPT, SCHEMA
wrong = 0
for line in open("incoming.jsonl"):
    t = json.loads(line)
    c = json.loads(ask([{"role": "system", "content": PROMPT}, {"role": "user", "content": t["text"]}],
                       response_format={"type": "json_schema", "json_schema": {"name": "ticket", "schema": SCHEMA}}).choices[0].message.content)
    if c["category"] != t["category"]:
        wrong += 1; print(f"{t['id']}  said {c['category']:<9} should be {t['category']:<9} {t['text'][:60]}")
print(f"{wrong} of 30 valid answers have the wrong category")
