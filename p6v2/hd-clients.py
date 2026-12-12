#!/srv/auto-lab/env/bin/python
"""Lab help desk admin: OAuth clients.
  hd-clients list
  hd-clients create <client> <scope>...   new client with a random secret
  hd-clients set <client> <scope>...      replace its allowed scopes (new tokens only)
  hd-clients rotate <client>              new secret; every token issued before now stops working
  hd-clients delete <client>"""
import json, os, secrets, sys, time
F = "/srv/auto-lab/secrets/ticketing-clients.json"
c = json.load(open(F))
def save():
    fd = os.open(F + ".new", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600); os.write(fd, json.dumps(c, indent=1).encode()); os.close(fd); os.replace(F + ".new", F)
cmd, *a = sys.argv[1:] or ["list"]
if cmd == "list":
    for k, v in c.items(): print(f"{k:<22} {' '.join(v['scopes']):<50} " + (f"rotated {time.strftime('%Y-%m-%d %H:%M', time.gmtime(v['not_before']))}" if v.get("not_before") else ""))
elif cmd == "create":
    if a[0] in c: sys.exit(f"{a[0]} exists")
    c[a[0]] = {"secret": secrets.token_urlsafe(32), "scopes": a[1:]}; save(); print(f"created {a[0]}: {' '.join(a[1:])} (secret in {F})")
elif cmd == "set": c[a[0]]["scopes"] = a[1:]; save(); print(f"{a[0]}: {' '.join(a[1:])}")
elif cmd == "rotate":
    c[a[0]].update(secret=secrets.token_urlsafe(32), not_before=time.time()); save(); print(f"{a[0]}: new secret; tokens issued before now are revoked")
elif cmd == "delete": del c[a[0]]; save(); print(f"{a[0]} deleted")
else: sys.exit(__doc__)
