"""Classify a ticket: structured output from the model, cached by model + prompt + text, a short timeout,
and keyword rules when the model is slow or down (with a circuit breaker)."""
import hashlib, json, os, time
os.environ.setdefault("MODEL_TIMEOUT", "3"); os.environ.setdefault("MODEL_RETRIES", "0")
import rules
from model import ask, MODEL
PROMPT = open(os.path.join(os.path.dirname(__file__), "prompt.txt")).read().strip()
SCHEMA = json.load(open(os.path.join(os.path.dirname(__file__), "schema.json")))
CACHE = "cache.json"; cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
state = {"failures": 0, "open_until": 0}
def classify(text, use_cache=True):
    key = hashlib.sha256(json.dumps([MODEL, PROMPT, text]).encode()).hexdigest()
    if use_cache and key in cache: return cache[key], "cache"
    if time.time() < state["open_until"]: return rules.classify(text), "rules (model skipped)"
    try:
        r = ask([{"role": "system", "content": PROMPT}, {"role": "user", "content": text}],
                response_format={"type": "json_schema", "json_schema": {"name": "ticket", "schema": SCHEMA}})
        c = json.loads(r.choices[0].message.content); state["failures"] = 0
        cache[key] = c; json.dump(cache, open(CACHE, "w")); return c, "model"
    except Exception as e:
        state["failures"] += 1
        if state["failures"] >= 3: state["open_until"] = time.time() + 60
        return rules.classify(text), f"rules ({type(e).__name__})"
