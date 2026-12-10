"""Score the ticket workflow against a labelled test set: category, priority, and whether the draft cites the right article.
python eval.py <label> [prompt-file]   ->  results/<label>.jsonl and one summary line"""
import json, math, os, re, sys
import classify
from model import ask
label = sys.argv[1]
MIN_SCORE = float(os.environ.get("MIN_SCORE", "2"))   # how good a match must be before we draft from it
if len(sys.argv) > 2: classify.PROMPT = open(sys.argv[2]).read().strip()
idx = json.load(open("index.json"))
STOP = set("how do i the a an to my what is can for of in on it and we you your with at be are when if".split())
words = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]
docs = [words(c["title"] + " " + c["section"] + " " + c["text"]) for c in idx["chunks"]]
def score(q, d): return sum(d.count(w) * math.log(1 + len(docs) / (1 + sum(w in x for x in docs))) for w in set(words(q)))
def draft(text):
    ranked = sorted(zip(idx["chunks"], docs), key=lambda p: -score(text, p[1]))
    top = [c for c, d in ranked[:3] if score(text, d) > MIN_SCORE]
    if not top: return None, "no article: goes to a person"
    context = "\n\n".join(f"[{c['kb']}] {c['title']}\n{c['text']}" for c in top)
    system = "Answer only from the articles below, and cite the article id in square brackets. If they don't answer it, say you don't know.\n\n" + context
    answer = ask([{"role": "system", "content": system}, {"role": "user", "content": text}]).choices[0].message.content
    cited = re.findall(r"\[(KB-\d+)\]", answer)
    return (cited[0] if cited else None), answer
os.makedirs("results", exist_ok=True)
rows, totals = [], {"category": 0, "priority": 0, "draft": 0, "to a person": 0}
with open(os.devnull, "w") as quiet:
    for line in open("testset.jsonl"):
        t = json.loads(line)
        got, _ = classify.classify(t, quiet)
        got = got or {}
        cited, answer = draft(t["text"])
        r = {"id": t["id"], "text": t["text"],
             "category": [t["category"], got.get("category")], "priority": [t["priority"], got.get("priority")],
             "draft": [t["kb"], cited], "answer": answer}
        for k in ("category", "priority", "draft"):
            r[k + "_ok"] = r[k][0] == r[k][1]; totals[k] += r[k + "_ok"]
        totals["to a person"] += not got
        rows.append(r)
with open(f"results/{label}.jsonl", "w") as f:
    for r in rows: f.write(json.dumps(r) + "\n")
n = len(rows)
print(f"{label}: category {totals['category']}/{n}  priority {totals['priority']}/{n}  draft cites right article {totals['draft']}/{n}  to a person {totals['to a person']}")
