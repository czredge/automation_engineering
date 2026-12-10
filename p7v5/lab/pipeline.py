"""The same job without an agent: the steps are always the same, so the code does them in order, and the model only writes.
python pipeline.py <ticket number>"""
import json, sys, time
from model import ask
from larkfield import HelpDesk
from kb_search import search_kb
t0 = time.time(); calls = 0
t = HelpDesk("report-bot", "tickets:read").request("GET", f"/tickets/{int(sys.argv[1])}")       # step 1: always look it up
articles = search_kb(t["title"])                                                               # step 2: always search
if articles == "No articles found.": print(f"HD-{t['id']}: no article for '{t['title']}': to a person"); sys.exit(0)
system = "Write a short suggested fix using only the articles below, and cite the article id in square brackets.\n\n" + articles
draft = ask([{"role": "system", "content": system}, {"role": "user", "content": t["title"]}]).choices[0].message.content; calls += 1   # step 3: one model call
print(f"HD-{t['id']} {t['title']}: {draft}")
print(f"model calls: {calls}, time: {time.time() - t0:.2f}s")
