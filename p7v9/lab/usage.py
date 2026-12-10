"""What classifying the test set costs: calls, tokens, time. python usage.py <prompt-file> [--structured]
Set PRICE_IN and PRICE_OUT to your provider's price per million tokens (a local model: leave them at 0)."""
import json, os, sys, time
from jsonschema import Draft202012Validator
from model import ask
PROMPT = open(sys.argv[1]).read().strip(); SCHEMA = json.load(open("schema.json")); check = Draft202012Validator(SCHEMA)
extra = {"response_format": {"type": "json_schema", "json_schema": {"name": "ticket", "schema": SCHEMA}}} if "--structured" in sys.argv else {}
calls = tin = tout = 0; start = time.time()
for t in map(json.loads, open("testset.jsonl")):
    msgs = [{"role": "system", "content": PROMPT}, {"role": "user", "content": t["text"]}]
    for attempt in (1, 2):
        r = ask(msgs, **extra); calls += 1; tin += r.usage.prompt_tokens; tout += r.usage.completion_tokens
        reply = r.choices[0].message.content
        try: ok = not list(check.iter_errors(json.loads(reply)))
        except json.JSONDecodeError: ok = False
        if ok: break
        msgs += [{"role": "assistant", "content": reply}, {"role": "user", "content": "That reply was invalid. Reply again with only the JSON object."}]
secs = time.time() - start; n = 30
pin, pout = float(os.environ.get("PRICE_IN", 0)), float(os.environ.get("PRICE_OUT", 0))
cost = (tin * pin + tout * pout) / 1e6
print(f"{n} tickets: {calls} calls, {tin} tokens in, {tout} tokens out, {secs:.1f}s")
print(f"per 1,000 tickets: {calls * 1000 // n} calls, {(tin + tout) * 1000 // n} tokens, cost {cost * 1000 / n:.2f} at {pin}/{pout} per million in/out")
