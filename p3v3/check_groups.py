# one-off: who in sales is missing their groups?
import json, urllib.request
TOKEN = open("/srv/auto-lab/secrets/directory-token").read().strip()
req = urllib.request.Request("http://localhost:8100/users?department=sales", headers={"Authorization": "Bearer " + TOKEN})
users = json.load(urllib.request.urlopen(req))
for u in users:
    for g in ["all-staff", "sales", "vpn-users"]:
        if g not in u["groups"]:
            print(u["username"], "is missing", g)
