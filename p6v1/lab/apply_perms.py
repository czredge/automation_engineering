"""Make the directory's service accounts match permissions.yaml, and show what changed."""
import json, subprocess, yaml
want = yaml.safe_load(open("permissions.yaml"))
have = json.load(open("/srv/auto-lab/data/directory-accounts.json"))
for name, perms in want.items():
    old = set(have[name]["perms"]); new = set(perms)
    if old != new:
        subprocess.run(["dir-accounts", "set", name, *perms], check=True, capture_output=True)
        print(f"{name:<16} " + " ".join([f"+{p}" for p in sorted(new - old)] + [f"-{p}" for p in sorted(old - new)]))
    else: print(f"{name:<16} unchanged")
for name in have.keys() - want.keys(): print(f"{name:<16} not in permissions.yaml: review it")
