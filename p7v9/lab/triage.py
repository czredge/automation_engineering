"""Classify tickets reliably: cache, short timeout, no hidden retries, and plain rules when the model is slow or down.
python triage.py <prompt-file> [--score]      every ticket is routed; triage.log says how"""
import hashlib, json, os, sys, time
os.environ.setdefault("MODEL_TIMEOUT", "3"); os.environ.setdefault("MODEL_RETRIES", "0")
import rules
from model import ask, MODEL
PROMPT = open(sys.argv[1]).read().strip(); SCHEMA = json.load(open("schema.json"))
cache = json.load(open("cache.json")) if os.path.exists("cache.json") else {}
failures, open_until = 0, 0                                         # circuit breaker: after 3 failures in a row, skip the model for 60 s
def model_classify(text):
    r = ask([{"role": "system", "content": PROMPT}, {"role": "user", "content": text}],
            response_format={"type": "json_schema", "json_schema": {"name": "ticket", "schema": SCHEMA}})
    return json.loads(r.choices[0].message.content)
def classify(text):
    global failures, open_until
    key = hashlib.sha256(json.dumps([MODEL, PROMPT, text]).encode()).hexdigest()   # model + prompt + ticket
    if key in cache: return cache[key], "cache"
    if time.time() < open_until: return rules.classify(text), "rules (model skipped)"
    try:
        c = model_classify(text); failures = 0; cache[key] = c; return c, "model"
    except Exception as e:
        failures += 1
        if failures >= 3: open_until = time.time() + 60
        return rules.classify(text), f"rules ({type(e).__name__})"
start = time.time(); routes, right = {}, 0
with open("triage.log", "a") as log:
    for t in map(json.loads, open("testset.jsonl")):
        t0 = time.time(); c, how = classify(t["text"]); ms = int((time.time() - t0) * 1000)
        routes[how] = routes.get(how, 0) + 1; right += c["category"] == t["category"]
        log.write(json.dumps({"at": time.strftime("%H:%M:%S"), "ticket": t["id"], "route": how, "ms": ms, "category": c["category"]}) + "\n")
        if how.startswith("rules (") and "skipped" not in how: print(f"{t['id']} {how} after {ms} ms")
json.dump(cache, open("cache.json", "w"))
print(f"30 tickets in {time.time() - start:.1f}s: " + ", ".join(f"{v} {k}" for k, v in routes.items()))
if "--score" in sys.argv: print(f"category right: {right}/30")
