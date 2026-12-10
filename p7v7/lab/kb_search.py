"""Search the knowledge base index (built in the retrieval lesson) and return the best chunks as text."""
import json, math, re
IDX = json.load(open("/srv/auto-lab/work/rag/index.json"))["chunks"]
STOP = set("how do i the a an to my what is can for of in on it and we you your with at be are when if".split())
words = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]
TEXT = [words(c["title"] + " " + c["section"] + " " + c["text"]) for c in IDX]
def search_kb(query, k=2):
    q = set(words(query)); n = len(IDX)
    score = lambda t: sum(t.count(w) * math.log(1 + n / (1 + sum(w in x for x in TEXT))) for w in q)
    best = [c for c, t in sorted(zip(IDX, TEXT), key=lambda ct: -score(ct[1])) if score(t) > 0][:k]
    return "\n\n".join(f"[{c['kb']}] {c['title']}{' - ' + c['section'] if c['section'] else ''}\n{c['text']}" for c in best) or "No articles found."
