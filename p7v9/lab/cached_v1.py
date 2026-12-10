"""Classify the test set with a cache, so the same ticket is never paid for twice. python cached_v1.py <prompt-file>"""
import hashlib, json, os, sys
from model import ask
PROMPT = open(sys.argv[1]).read().strip()
cache = json.load(open("cache_v1.json")) if os.path.exists("cache_v1.json") else {}
calls = 0
for t in map(json.loads, open("testset.jsonl")):
    key = hashlib.sha256(t["text"].encode()).hexdigest()            # the ticket text
    if key not in cache:
        r = ask([{"role": "system", "content": PROMPT}, {"role": "user", "content": t["text"]}], response_format={"type": "json_schema", "json_schema": {"name": "ticket", "schema": json.load(open("schema.json"))}})
        cache[key] = json.loads(r.choices[0].message.content); calls += 1
    if t["id"] == "M-03": print("M-03 ->", cache[key]["category"])
json.dump(cache, open("cache_v1.json", "w"))
print(f"{calls} model calls, {30 - calls} from the cache")
