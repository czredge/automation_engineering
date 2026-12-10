#!/srv/auto-lab/env/bin/python
"""Lab directory admin: service accounts.
  dir-accounts list
  dir-accounts create <name> <perm>...   new account; its token goes to /srv/auto-lab/secrets/dir-<name> (mode 600), only the hash is stored
  dir-accounts set <name> <perm>...      replace an account's permissions
  dir-accounts disable|enable <name>
  dir-accounts rotate <name>             new token for the account"""
import hashlib, json, os, secrets, sys
F = "/srv/auto-lab/data/directory-accounts.json"
acc = json.load(open(F)) if os.path.exists(F) else {}
def save(): json.dump(acc, open(F, "w"), indent=1)
def new_token(name):
    tok = secrets.token_urlsafe(32); path = f"/srv/auto-lab/secrets/dir-{name}"
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600); os.write(fd, tok.encode()); os.close(fd)
    acc.setdefault(name, {})["sha256"] = hashlib.sha256(tok.encode()).hexdigest(); return path
cmd, *a = sys.argv[1:] or ["list"]
if cmd == "list":
    for n, x in acc.items(): print(f"{n:<18} {'enabled ' if x.get('enabled', True) else 'DISABLED'} {' '.join(x['perms'])}")
elif cmd == "create":
    if a[0] in acc: sys.exit(f"{a[0]} exists")
    path = new_token(a[0]); acc[a[0]].update(perms=a[1:], enabled=True); save(); print(f"created {a[0]}: token in {path}")
elif cmd == "set": acc[a[0]]["perms"] = a[1:]; save(); print(f"{a[0]}: {' '.join(a[1:])}")
elif cmd in ("disable", "enable"): acc[a[0]]["enabled"] = cmd == "enable"; save(); print(f"{a[0]} {cmd}d")
elif cmd == "rotate": path = new_token(a[0]); save(); print(f"{a[0]}: new token in {path}; the old one stopped working")
else: sys.exit(__doc__)
