"""Export an n8n workflow as JSON, the way you'd keep it in Git: python export_wf.py <name> <file>"""
import json, sys
sys.path.insert(0, "/srv/auto-lab/work/n8n")
from n8n_api import call
w = [x for x in call("GET", "/workflows")["data"] if x["name"] == sys.argv[1]][0]
full = call("GET", f"/workflows/{w['id']}")
json.dump(full, open(sys.argv[2], "w"), indent=2, sort_keys=True); print(f"exported '{sys.argv[1]}' to {sys.argv[2]}")
