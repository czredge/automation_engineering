"""Access review for the directory's service accounts: python review.py <since>
Per account: what it may do, what it used, what it never used (candidates to remove), what it was refused.
Any use of break-glass is reported, and the review is emailed to it-ops."""
import json, smtplib, sqlite3, sys, collections, yaml
from email.message import EmailMessage
PERM = {"get_user": "users:read", "list_users": "users:read", "create_user": "users:create", "patch_user": "users:update",
        "add_member": "groups:add", "remove_member": "groups:remove", "list_groups": "groups:read"}
since = sys.argv[1]
c = sqlite3.connect("file:/srv/auto-lab/data/directory.db?mode=ro", uri=True)
accounts = json.load(open("/srv/auto-lab/data/directory-accounts.json")); reviewed = yaml.safe_load(open("permissions.yaml"))
used, denied, glass = collections.defaultdict(set), collections.defaultdict(set), []
for at, caller, action, target in c.execute("SELECT at, caller, action, target FROM log WHERE at >= ? ORDER BY at", (since,)):
    if action.startswith("DENIED"): denied[caller].add(action.split()[1]); continue
    p = PERM[action]; used[caller].add(p)
    if action in ("add_member", "remove_member"): used[caller].add(p + ":" + target.split(":")[1])
    if caller == "break-glass": glass.append(f"{at[:16]}  {action} {target}")
lines = [f"Directory access review since {since[:16]}", ""]
for name, a in accounts.items():
    perms = a["perms"]; unused = [p for p in perms if p != "*" and p not in used[name]]
    flags = [] if a.get("enabled", True) else ["DISABLED"]
    if sorted(perms) != sorted(reviewed.get(name, [])): flags.append("differs from permissions.yaml")
    if not used[name] and name != "break-glass": flags.append("not used at all")
    lines.append(f"{name:<16} {len(perms)} granted, {len(perms) - len(unused) if '*' not in perms else '*'} used" + (f"   unused: {' '.join(unused)}" if unused and name != "break-glass" else "")
                 + (f"   refused: {' '.join(sorted(denied[name]))}" if denied[name] else "") + (f"   [{'; '.join(flags)}]" if flags else ""))
others = sorted(set(used) - set(accounts))
if others: lines.append(f"callers that are not service accounts: {', '.join(others)}")
lines += ["", f"break-glass used {len(glass)} time(s)" + (":" if glass else "")] + [f"  {g}" for g in glass]
if glass: lines.append("  -> find out who and why, then rotate it: dir-accounts rotate break-glass")
print("\n".join(lines))
m = EmailMessage(); m["From"] = "it-automation@larkfield.example"; m["To"] = "it-ops@larkfield.example"
m["Subject"] = ("BREAK-GLASS USED - " if glass else "") + "directory access review"; m.set_content("\n".join(lines))
with smtplib.SMTP("localhost", 1025) as s: s.send_message(m)
