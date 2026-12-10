"""Make the same change in n8n as a person would in the editor: edit the 'Post to chat' node's text, then save."""
import sys
sys.path.insert(0, "/srv/auto-lab/work/n8n")
from n8n_api import call
w = [x for x in call("GET", "/workflows")["data"] if x["name"] == "Ticket to chat"][0]
full = call("GET", f"/workflows/{w['id']}")
for n in full["nodes"]:
    if n["name"] == "Post to chat":
        n["parameters"]["jsonBody"] = n["parameters"]["jsonBody"].replace("'\\nRequester: ' + $json.requester", "'\\nRequester: ' + $json.requester + ' (reply in the ticket, not here)'")
call("PUT", f"/workflows/{w['id']}", json={k: full[k] for k in ("name", "nodes", "connections", "settings")})
call("POST", f"/workflows/{w['id']}/activate"); print("saved and activated")
