"""Classify tickets with checks: allowed values in the prompt, schema validation, one retry with the error,
and a person when it still fails. Every raw reply is logged. python classify.py [--structured]"""
import json, sys, time, collections
from jsonschema import Draft202012Validator
from model import ask
SCHEMA = json.load(open("schema.json")); check = Draft202012Validator(SCHEMA)
PROMPT = ("Classify this help desk ticket. Reply with only a JSON object, no other text, with: "
          "category (must be one of: access, hardware, software, network, account, other), "
          "priority (must be one of: low, normal, high, urgent), and summary (one short sentence).")
STRUCTURED = "--structured" in sys.argv
def problems(reply):
    try: return [e.message for e in check.iter_errors(json.loads(reply))]
    except json.JSONDecodeError: return ["not JSON"]
def classify(t, log):
    msgs = [{"role": "system", "content": PROMPT}, {"role": "user", "content": t["text"]}]
    extra = {"response_format": {"type": "json_schema", "json_schema": {"name": "ticket", "schema": SCHEMA}}} if STRUCTURED else {}
    for attempt in (1, 2):
        reply = ask(msgs, **extra).choices[0].message.content
        errs = problems(reply)
        log.write(json.dumps({"at": time.strftime("%H:%M:%S"), "ticket": t["id"], "attempt": attempt, "reply": reply, "problems": errs}) + "\n")
        if not errs: return json.loads(reply), attempt
        msgs += [{"role": "assistant", "content": reply},
                 {"role": "user", "content": f"That reply was invalid: {errs[0]}. Reply again with only the JSON object."}]
    return None, attempt
def main():
    outcome = collections.Counter()
    with open("replies.jsonl", "a") as log:
        for line in open("incoming.jsonl"):
            t = json.loads(line); c, attempts = classify(t, log)
            if c is None: outcome["to a person"] += 1; print(f"{t['id']}  -> a person: still invalid after 2 tries")
            else: outcome["first try" if attempts == 1 else "after a retry"] += 1
    print(dict(outcome))
if __name__ == "__main__": main()
