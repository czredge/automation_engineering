"""Answer from the knowledge base: find the best chunks, give only those to the model, and check the answer cites one of them.
python rag.py "<question>" """
import json, math, os, re, sys, glob
from model import ask
STOP = set("how do i the a an to my what is can for of in on it and we you your with at be are when if".split())
words = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]
idx = json.load(open("index.json"))
stale = [os.path.basename(p) for p in glob.glob("kb/*.md") if os.path.getmtime(p) > idx["built_from"].get(os.path.basename(p), 0)]
if stale: print(f"WARNING: index is older than {', '.join(stale)}: answers may be out of date (run index.py)")
def score(q, c):
    text = words(c["title"] + " " + c["section"] + " " + c["text"])
    n = len(idx["chunks"]); df = lambda w: sum(w in words(x["title"] + " " + x["section"] + " " + x["text"]) for x in idx["chunks"])
    return sum(text.count(w) * math.log(1 + n / (1 + df(w))) for w in set(words(q)))
q = sys.argv[1]
top = [c for c in sorted(idx["chunks"], key=lambda c: -score(q, c))[:3] if score(q, c) > 0]
if not top:      # nothing to answer from: don't ask the model (it would answer anyway), and tell whoever owns the articles
    open("gaps.log", "a").write(q + "\n")
    print("I don't know: no article covers that. (Logged for the knowledge base owners.)"); sys.exit(0)
context = "\n\n".join(f"[{c['kb']}] {c['title']}{' - ' + c['section'] if c['section'] else ''}\n{c['text']}" for c in top)
system = ("You are Larkfield's IT help assistant. Answer only from the articles below, and cite the article id in square brackets. "
          "If the articles don't answer the question, say you don't know.\n\n" + context)
answer = ask([{"role": "system", "content": system}, {"role": "user", "content": q}]).choices[0].message.content
cited = set(re.findall(r"\[(KB-\d+)\]", answer)); given = {c["kb"] for c in top}
print(answer)
print("retrieved:", ", ".join(c["id"] for c in top) or "nothing")
if "don't know" not in answer.lower():
    print("citation check:", "ok" if cited and cited <= given else f"FAILED (cited {sorted(cited) or 'nothing'}, given {sorted(given)})")
