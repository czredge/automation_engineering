"""Build the search index: split each article into chunks at its headings, and keep where each chunk came from.
python index.py            writes index.json"""
import glob, json, os, re
chunks = []
for path in sorted(glob.glob("kb/*.md")):
    kb = os.path.basename(path)[:-3]; text = open(path).read()
    title = text.splitlines()[0].lstrip("# ").strip()
    for n, part in enumerate(re.split(r"\n(?=## )", text), start=1):
        head = part.splitlines()[0].lstrip("# ").strip()
        body = " ".join(part.splitlines()[1:]).strip()
        chunks.append({"id": f"{kb}#{n}", "kb": kb, "title": title, "section": head if n > 1 else "", "text": body})
json.dump({"built_from": {os.path.basename(p): os.path.getmtime(p) for p in glob.glob("kb/*.md")}, "chunks": chunks}, open("index.json", "w"), indent=1)
print(f"{len(chunks)} chunks from {len(glob.glob('kb/*.md'))} articles")
