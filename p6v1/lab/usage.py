"""What did each account actually use? python usage.py [since, e.g. 2026-11-28T15:00]  - from the directory's log."""
import json, sqlite3, sys, collections
PERM = {"get_user": "users:read", "list_users": "users:read", "create_user": "users:create", "patch_user": "users:update",
        "add_member": "groups:add", "remove_member": "groups:remove", "list_groups": "groups:read"}
since = sys.argv[1] if len(sys.argv) > 1 else ""
c = sqlite3.connect("file:/srv/auto-lab/data/directory.db?mode=ro", uri=True)
accounts = json.load(open("/srv/auto-lab/data/directory-accounts.json"))
used = collections.defaultdict(collections.Counter)
for caller, action, target in c.execute("SELECT caller, action, target FROM log WHERE at >= ?", (since,)):
    if action.startswith("DENIED"): used[caller]["DENIED " + action.split()[1] + " " + target.split("/")[-1]] += 1; continue
    p = PERM[action]
    if action in ("add_member", "remove_member"): p += ":" + target.split(":")[1]
    used[caller][p] += 1
for name in list(accounts) + [n for n in used if n not in accounts]:
    granted = " ".join(accounts.get(name, {}).get("perms", ["(not a service account)"]))
    print(f"{name:<16} granted: {granted}")
    print(f"{'':<16} used:    {', '.join(f'{p} x{n}' for p, n in sorted(used[name].items())) or 'nothing'}")
